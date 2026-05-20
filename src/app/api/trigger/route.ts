import { NextResponse } from 'next/server';

export async function POST(request: Request) {
  try {
    const { name, email } = await request.json();

    if (!email) {
      return NextResponse.json({ error: 'Email is required' }, { status: 400 });
    }

    const githubToken = process.env.GITHUB_PAT;
    const githubRepo = "suvadeepd8work-source/App-review-insight-analyzer";

    if (!githubToken) {
      return NextResponse.json(
        { error: 'GitHub Personal Access Token (GITHUB_PAT) is not configured in Vercel. Please add it in project settings.' },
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
