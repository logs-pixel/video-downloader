const REPO = "logs-pixel/video-downloader";
const EXE_URL = `https://github.com/${REPO}/releases/latest/download/${encodeURIComponent("영상다운로더.exe")}`;

export default function Home() {
  return (
    <main className="mx-auto flex min-h-screen max-w-xl flex-col justify-center gap-6 px-6 py-16">
      <h1 className="text-3xl font-bold tracking-tight text-slate-900">영상 다운로더</h1>
      <p className="text-base leading-[1.8] text-slate-600 [word-break:keep-all]">
        영상 파일 링크를 붙여넣으면 컴퓨터에 바로 저장해 드려요. 설치 없이 실행 파일 하나로 쓸 수 있어요.
      </p>
      <a
        href={EXE_URL}
        className="inline-flex w-fit items-center rounded-lg bg-slate-900 px-6 py-3 font-semibold text-white hover:bg-slate-700"
      >
        Windows용 다운로드 (.exe)
      </a>
      <p className="text-sm leading-[1.7] text-slate-500 [word-break:keep-all]">
        내려받은 파일을 더블클릭해 실행하세요. 다운로드는 저작권을 지키는 범위에서만 사용해 주세요.
      </p>
    </main>
  );
}
