const REPO = "logs-pixel/video-downloader";
const EXE_URL = `https://github.com/${REPO}/releases/latest/download/VideoDownloader.exe`;

export default function Home() {
  return (
    <main className="min-h-screen bg-[#f4f6f4] px-5 py-10 text-[#203a32] sm:px-10">
      <div className="mx-auto flex min-h-[calc(100vh-5rem)] max-w-5xl flex-col">
        <header className="flex items-center justify-between border-b border-[#d5ddd8] pb-5">
          <a href="/" className="text-base font-bold tracking-tight">내 영상 저장</a>
          <span className="rounded-full border border-[#cad5ce] px-3 py-1 text-xs text-[#50635c]">Windows용 프로그램</span>
        </header>
        <section className="grid flex-1 items-center gap-10 py-12 md:grid-cols-[1.15fr_0.85fr] md:gap-16">
          <div>
            <p className="mb-5 text-sm font-medium text-[#39725d]">내 영상, 내 컴퓨터에</p>
            <h1 className="max-w-xl text-4xl font-bold leading-[1.25] tracking-[-0.04em] sm:text-5xl [word-break:keep-all]">
              저장 권한이 있는 영상을 간편하게 보관하세요.
            </h1>
            <p className="mt-6 max-w-lg text-base leading-[1.8] text-[#50635c] [word-break:keep-all]">
              주소를 프로그램에 붙여넣고 저장 위치를 고르면 돼요. 다운로드는 내 PC에서 진행되고 영상이나 주소가 이 웹사이트로 전송되지 않아요.
            </p>
            <a href={EXE_URL} className="mt-8 inline-flex min-h-12 items-center rounded-md bg-[#24614c] px-6 py-3 font-semibold text-white hover:bg-[#194b39] focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[#24614c]">
              Windows 프로그램 다운로드
            </a>
            <p className="mt-3 text-sm text-[#63736c]">무료 · Windows 10/11 · exe 파일</p>
          </div>
          <aside className="border-l-2 border-[#b6c9be] bg-white/70 px-6 py-7 sm:px-8">
            <h2 className="text-lg font-bold">사용 순서</h2>
            <ol className="mt-5 space-y-5 text-sm leading-[1.75] text-[#50635c] [word-break:keep-all]">
              <li><strong className="text-[#203a32]">프로그램 열기</strong><br />내려받은 파일을 실행해요. Windows 보안 경고가 나타날 수 있어요.</li>
              <li><strong className="text-[#203a32]">영상 주소 붙여넣기</strong><br />저장 권한이 있고 서비스에서 허용하는 영상만 이용해 주세요.</li>
              <li><strong className="text-[#203a32]">저장 위치 선택</strong><br />진행률을 확인하고 저장된 파일을 열어요.</li>
            </ol>
            <p className="mt-7 border-t border-[#e0e7e2] pt-5 text-xs leading-[1.7] text-[#6b7771] [word-break:keep-all]">
              로그인·유료 콘텐츠의 접근 제한이나 DRM은 우회하지 않아요. 각 서비스의 약관과 저작권을 지켜 주세요.
            </p>
          </aside>
        </section>
        <footer className="border-t border-[#d5ddd8] pt-4 text-xs text-[#6b7771]">개인적으로 보관할 권리가 있는 영상에만 사용해 주세요.</footer>
      </div>
    </main>
  );
}
