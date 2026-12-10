#!/usr/bin/env bash
# 유정 님이 github.com/new 에서 hellobaniel-boop/kids-english-plus (Public) 를 만든 뒤 이 스크립트를 실행하세요.
set -euo pipefail
REPO=hellobaniel-boop/kids-english-plus
cd "$(dirname "$0")/.."

echo "1) 원격 확인"
gh repo view "$REPO" --json name,visibility,url --jq '"   \(.name) \(.visibility) \(.url)"'

echo "2) 푸시"
git remote remove origin 2>/dev/null || true
git remote add origin "https://github.com/$REPO.git"
git push -u origin main

echo "3) GitHub Pages 활성화 시도"
if gh api "repos/$REPO/pages" >/dev/null 2>&1; then
  echo "   이미 활성화됨"
else
  gh api -X POST "repos/$REPO/pages" \
    -f "source[branch]=main" -f "source[path]=/" >/dev/null 2>&1 \
    && echo "   활성화 요청 완료" \
    || echo "   ⚠ 권한 없음 → GitHub 저장소 Settings → Pages → Deploy from a branch → main / (root) 를 직접 켜 주세요"
fi

echo "4) 상태"
gh api "repos/$REPO/pages" --jq '"   status=\(.status) url=\(.html_url)"' 2>/dev/null || true
echo "   (빌드는 1~2분 걸립니다: https://github.com/$REPO/actions 또는 저장소 Pages 화면에서 확인)"
