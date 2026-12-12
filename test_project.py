import pytest

import config
from main import 읽기, 정제

설정 = config.DOMAINS["배달주문"]


def 행(금액):
    return {"날짜": "2026-03-01", "음식종류": "치킨", "금액": 금액}


def test_정상_행은_남는다():
    남김, 버림 = 정제([행("20000")], 설정)
    assert 남김 == [("2026-03-01", "치킨", 20000)]


def test_빈_금액은_버린다():
    남김, 버림 = 정제([행("")], 설정)
    assert 남김 == []
    assert 버림["수치가 비어 있음"] == 1


@pytest.mark.parametrize("금액, 남는가", [("79999", True), ("80000", True), ("80001", False)])
def test_최댓값_80000은_유효하다(금액, 남는가):
    남김, 버림 = 정제([행(금액)], 설정)
    assert (len(남김) == 1) == 남는가


def test_똑같은_행은_한_번만_센다():
    남김, 버림 = 정제([행("20000"), 행("20000")], 설정)
    assert len(남김) == 1
    assert 버림["중복"] == 1


def test_없는_파일이면_오류가_난다():
    with pytest.raises(FileNotFoundError):
        읽기("data/없는파일.csv")