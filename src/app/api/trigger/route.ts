import { NextResponse } from 'next/server';

export async function POST(request: Request) {
  try {
    const { name, email } = await request.json();

    if (!email) {
      return NextResponse.json({ error: 'Email is required' }, { status: 400 });
    }

    const backendApiUrl = process.env.BACKEND_API_URL || process.env.RAILWAY_API_URL;

    // Flow 1: If Backend API URL is configured, route request directly to the Docker backend on Railway/Render
    if (backendApiUrl) {
      console.log(`Routing trigger request directly to container backend: ${backendApiUrl}`);
      // Trim trailing slash if present
      const cleanUrl = backendApiUrl.replace(/\/$/, "");
      const response = await fetch(`${cleanUrl}/api/run-pipeline?email=${encodeURIComponent(email)}&name=${encodeURIComponent(name || 'Suvadeep')}`, {

        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        }
      });

      if (!response.ok) {
        const errorText = await response.text();
        return NextResponse.json({ error: `Railway API failed: ${errorText}` }, { status: response.status });
      }

      return NextResponse.json({
        success: true,
        message: 'GROWW review analyzer pipeline has been successfully triggered directly on your Railway Docker container!'
      });
    }

    // Flow 2: Fallback to GitHub Actions dispatch if Railway URL is not configured
    const githubToken = process.env.GITHUB_PAT;
    const githubRepo = "suvadeepd8work-source/App-review-insight-analyzer";

    if (!githubToken) {
      return NextResponse.json(
        { error: 'Neither BACKEND_API_URL nor GITHUB_PAT environment variables are configured on Vercel.' },
        { status: 500 }
      );
    }

    const response = await fetch(`https://api.github.com/repos/${githubRepo}/actions/workflows/weekly_pulse.yml/dispatches`, {
      method: 'POST',
      headers: {
        'Accept': 'application/vnd.github+json',
        'Authorization': `Bearer ${githubToken}`,
        'X-GitHub-Api-Version': '2022-11-28',
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        ref: 'main',
        inputs: {
          email,
          name: name || 'Suvadeep'
        }
      })
    });

    if (!response.ok) {
      const errorText = await response.text();
      return NextResponse.json({ error: `GitHub API failed: ${errorText}` }, { status: response.status });
    }

    return NextResponse.json({ 
      success: true, 
      message: 'GROWW review analyzer pipeline has been successfully triggered in the cloud via GitHub Actions!' 
    });
  } catch (error: any) {
    return NextResponse.json({ error: error.message }, { status: 500 });
  }
}
