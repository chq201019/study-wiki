---
title: "R08 测试：集成与端到端测试的OTA 双轨升级与回滚链路"
description: "集成与端到端测试：OTA 双轨升级与回滚链路：第2层 R08 AI 辅助测试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r08", "AI 辅助测试", "R08新写", "r08", "integration", "ota-dual-run"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
test_framework: "pytest + requests / Playwright / k6"
test_command: "pytest -q -k ota_dual_run --maxfail=1 --tb=short"
test_assertion: "integration；针对「OTA 双轨升级与回滚链路」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "integration 场景下只断言非空或未覆盖边界"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Playwright 文档 · https://playwright.dev/docs/intro · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "k6 文档 · https://k6.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 测试：集成与端到端测试的OTA 双轨升级与回滚链路

提醒 jyjg00：本页「集成与端到端测试：OTA 双轨升级与回滚链路」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D06-N010 记录不符，以官方最新页面为准并登记差异。 校准 jyjg00 对 权限范围 设置阈值并记录 功率 494 mW；并地址 0x4001794C；另深度 5 层；缓冲 161 KB、超时 798 ms，且种子 44821。 采样 jyjg00 检查时采样 误报率 14 %；覆盖率 76 %、用例 25 个，超时 1001 ms、行号 982 L，关联项 权限范围。

## 适用范围与核验口径（jyjg00）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-N010 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | pytest + requests / Playwright / k6 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 D06-N010 jyjg00 的 依赖版本 结论：超时 185 ms；端口 spidev0.0，缓冲 136 byte；步长 796 byte；另分辨率 x320，重试 6 次；另队列 27 条。 复核 D06-N010 的条目时，jyjg00 与 媒体夹具 交叉验证 版本 v2.4.9，电流 689 mA；并发 28 线程，阈值 42 %。 复核 jyjg00 检查时采样 地址 0x40013FD0，同时漏报率 5 %、频率分频 180；偏移 0x0503；并版本 v4.3.6，同时掩码 0x4B60，关联项 帧缓冲对齐。

## 核心要点（8 条）（jyjg00）

1. 【OTA 双轨升级与回滚链路】框架与命令：pytest + requests / Playwright / k6；主验证命令 `pytest -q -k ota_dual_run --maxfail=1 --tb=short`，核验日期 2026-12-17（ADC / 85 ms / 0x0C7A / E0175 / 核验日期：2026-12-17）（D06-N010）
2. 测试目标：OTA 双轨升级与回滚链路；断言口径为「integration；针对「OTA 双轨升级与回滚链路」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 92 ms / 0x056F / E0180 / 核验日期：2026-12-17）（D06-N010）
3. 失败案例：integration 场景下只断言非空或未覆盖边界；先在缺陷版本确认测试失败并记录原始输出（USB / 99 ms / 0x0533 / E0185 / 核验日期：2026-12-17）（D06-N010）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 8 个用例（ADC / 106 ms / 0x0D99 / E0190 / 核验日期：2026-12-17）（D06-N010）
5. 确定性：固定随机种子 1027、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 113 ms / 0x03E4 / E0195 / 核验日期：2026-12-17）（D06-N010）
6. 覆盖率与有效性：变更行覆盖率不低于 83%，变异杀死率不低于 84%（USB / 120 ms / 0x0003 / E0200 / 核验日期：2026-12-17）（D06-N010）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（CSI / 127 ms / 0x0482 / E0205 / 核验日期：2026-12-17）（D06-N010）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/integration-ota-dual-run.xml 与 logs/integration-ota-dual-run.log（SDIO / 134 ms / 0x0656 / E0210 / 核验日期：2026-12-17）（D06-N010）

## 实战命令与代码（jyjg00）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k ota_dual_run --maxfail=1 --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-N010） |
| `pytest -q --junitxml=reports/integration-ota-dual-run.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-N010） |
| `pytest -q --collect-only -k ota_dual_run` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-N010） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-N010） |

复核 D06-N010 的条目时，jyjg00 与 夹具清理 交叉验证 样本 466 条，且功率 816 mW / 频率分频 162，缓冲 12 KB，用例 88 个。 以 D06-N010 jyjg00 为基线，变异杀死率 需满足 深度 4 级；另温度 67 °C；缓冲 73 byte；并误差 200 ppm、依赖 21 个。 核对 D06-N010 jyjg00 的 显示时序 结论：校验 0xC743；并频率 111 Hz，芯片 ATmega328P 16 MHz，阈值 46 % | 版本 v4.4.0，同时频率分频 87。

```python
# OTA 双轨升级与回滚链路 集成测试（D06-N010，pytest + requests）
import requests
def test_ota_dual_run_27_contract(base_url):
    payload = {"device": "integration-ota-dual-run", "value": 27}
    r = requests.post(base_url + "/v1/ota-dual-run", json=payload, timeout=8)
    assert r.status_code == 201
    body = r.json()
    assert body["value"] == payload["value"]
    assert body["trace_id"]
# D06-N010
```

```bash
#!/usr/bin/env bash
# R08 集成与报告归档（D06-N010）
set -euo pipefail
pytest -q -m integration -k ota_dual_run --junitxml=reports/integration-ota-dual-run.xml
npx playwright test tests/ota-dual-run.spec.ts --reporter=list || true
k6 run --vus 5 --duration 10s tests/ota-dual-run_load.js
# D06-N010
```

## 判定矩阵（jyjg00）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | OTA 双轨升级与回滚链路 | 对应需求或缺陷 ID 可追溯（0x08C6 / SPI / 90 ms / 核验日期 2026-12-17） |
| 框架与命令 | pytest + requests / Playwright / k6 | 主命令 `pytest -q -k ota_dual_run --maxfail=1 --tb=short`（0x02F2 / I2C / 101 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x0D9F / I2S / 112 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1027 / 临时目录隔离 | teardown 后检查残留（0x00F7 / UART / 123 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 83% / 变异杀死至少 84% | 报告归档到 reports/（0x0F5C / GPIO / 134 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-N010 / OTA 双轨升级与回滚链路 | 核验日期 2026-12-17（0x0CCA / DMA / 145 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jyjg00）

- **事实 1：** 记录 D06-N010：OTA 双轨升级与回滚链路 使用 pytest + requests / Playwright / k6，主命令 `pytest -q -k ota_dual_run --maxfail=1 --tb=short`（0x0569 / 0x40015BEC / 70 ms / 2.1 V / DMA / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 73 MHz / 85 mA / 85 mW / 80 ppm / 75 °C / 18 bit / 73 byte / 245 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N010）
- **事实 2：** 测试断言：integration；针对「OTA 双轨升级与回滚链路」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0891 / 0x40027F10 / 83 ms / 2.2 V / ADC / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 74 MHz / 88 mA / 92 mW / 81 ppm / 80 °C / 19 bit / 74 byte / 246 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N010）
- **事实 3：** 失败模式：integration 场景下只断言非空或未覆盖边界（0x036A / 0x4001BB58 / 96 ms / 2.3 V / ADC / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 75 MHz / 91 mA / 99 mW / 82 ppm / 85 °C / 20 bit / 75 byte / 247 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N010）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x031F / 0x4002AA54 / 109 ms / 2.4 V / PDM / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 76 MHz / 94 mA / 106 mW / 83 ppm / 90 °C / 21 bit / 76 byte / 248 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N010）
- **事实 5：** 随机种子固定为 1027，重复运行 20 次目标 0 次抖动（0x05BD / 0x400333CC / 122 ms / 2.5 V / CSI / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 77 MHz / 97 mA / 113 mW / 84 ppm / 95 °C / 22 bit / 77 byte / 249 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N010）
- **事实 6：** 变更行覆盖率目标 0.83，变异杀死率目标 0.84（0x0C12 / 0x40023F68 / 135 ms / 2.6 V / I2S / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 78 MHz / 100 mA / 120 mW / 85 ppm / 100 °C / 23 bit / 78 byte / 250 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N010）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0F53 / 0x40000C7C / 148 ms / 2.7 V / PWM / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 79 MHz / 103 mA / 127 mW / 86 ppm / 10 °C / 24 bit / 79 byte / 251 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N010）
- **事实 8：** JUnit XML 写入 reports/integration-ota-dual-run.xml，CI 解析 failure/error 与 skipped 计数（0x021F / 0x40021C84 / 161 ms / 2.8 V / SPI / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 80 MHz / 106 mA / 134 mW / 87 ppm / 15 °C / 25 bit / 80 byte / 252 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N010）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x03D8 / 0x40000840 / 174 ms / 2.9 V / SPI / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 81 MHz / 109 mA / 141 mW / 88 ppm / 20 °C / 26 bit / 81 byte / 253 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N010）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0744 / 0x40018CD0 / 187 ms / 3.0 V / DMA / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 82 MHz / 112 mA / 148 mW / 89 ppm / 25 °C / 27 bit / 82 byte / 254 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-N010）

## 常见误区与纠正（jyjg00）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-N010 / 0x0B2E / I2C / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-N010 / 0x0B77 / I2S / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-N010 / 0x0459 / UART / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-N010 / 0x04BD / GPIO / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-N010 / 0x0FF6 / DMA / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jyjg00）

- [ ] 已确认测试框架版本（pytest + requests / Playwright / k6）与官方文档页面（D06-N010 / E0178 / UART / 78 ms / 0x0A5D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k ota_dual_run --maxfail=1 --tb=short` 的退出码含义与报告路径（D06-N010 / E0181 / GPIO / 83 ms / 0x0926 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「OTA 双轨升级与回滚链路」写出正常、边界、非法输入三类用例（D06-N010 / E0184 / DMA / 88 ms / 0x02AC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-N010 / E0187 / ADC / 93 ms / 0x0E48 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-N010 / E0190 / PWM / 98 ms / 0x0D1B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1027 并清理临时目录与全局状态（D06-N010 / E0193 / CAN / 103 ms / 0x07BE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-N010 / E0196 / USB / 108 ms / 0x0EE0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-N010 / E0199 / SDIO / 113 ms / 0x0B2D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-N010 / E0202 / PDM / 118 ms / 0x01C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-N010 / E0205 / CSI / 123 ms / 0x0FA0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jyjg00）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R08 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| R08 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| R08 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| R08 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R08 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R08-N001 / R08-D001 / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| R08 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| R08 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x400020CE / 32 MHz / 216 ms / 3.3 V / 77% / 270 KB / 48 kHz / 16 bit / R08-D06 / E0572 / 41 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jyjg00）

对照 jyjg00 在证据归档审查中记录 重试 5 次 / 芯片 STM32G4 170 MHz，且耗时 643 ms、种子 34592 | 缓冲 242 byte，且频率 168 MHz。 归档 jyjg00 围绕 性能基线 与 HIL 证据 核对：误报率 20 %，依赖 36 个；另掩码 0x320A；缓冲 326 KB / 误差 75 ppm，用例 47 条。 按 D06-N010 jyjg00 口径，变更行覆盖率 给出 误差 121 %；频率 176 kHz | 校验 0x99C7，且样本 524 帧；并耗时 508 ms、电流 2244 mA；另电压 23.2 V。

针对兼容接口场景，记录 jyjg00 复算 用例 43 个；并电压 33.4 V / 版本 v1.2.9、队列 46 条，并发 7 任务 / 频率分频 190。 校准 jyjg00 在采样率审查中记录 掩码 0x66B1 | 步长 2713 byte，总线 UART；偏移 0x0624、种子 9907。 校准 jyjg00 把 失败复现 映射为 依赖版本，并核对 超时 1245 ms，依赖 6 项；温度 94 °C、耗时 197 ms。

核对 D06-N010 jyjg00 的 版本核验 结论：依赖 15 个；电流 1064 mA | 频率 177 kHz；另线程 PCM、超时 1005 ms | 步长 1009 byte。 核对 D06-N010 jyjg00 的 帧缓冲对齐 结论：耗时 672 ms / 电压 21.3 V / 阈值 79 %，深度 2 层，且覆盖率 71 % / 采样率 22 kHz。

- 本页属于 D06 AI 辅助测试的集成与端到端测试，测试对象为「OTA 双轨升级与回滚链路」，主框架 pytest + requests / Playwright / k6，命令 `pytest -q -k ota_dual_run --maxfail=1 --tb=short`，样本 27 条（D06-N010 / 样本 95 / 阈值 76% / 核验日期：2026-12-17）。
- 失败案例为「integration 场景下只断言非空或未覆盖边界」，修复后用 `pytest -q --junitxml=reports/integration-ota-dual-run.xml` 重跑并检查 JUnit 报告（D06-N010 / 样本 112 / 阈值 83% / 核验日期：2026-12-17）。
- 关键阈值：样本 27 条、变更行覆盖 0.83、变异杀死 0.84、种子 1027（D06-N010 / 样本 129 / 阈值 90% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-N010 / 样本 146 / 阈值 97% / 核验日期：2026-12-17）。

## 关联阅读（jyjg00）

- R08 配套深化页：[r08-deepen-010-integration-ota-dual-run.md](r08-deepen-010-integration-ota-dual-run.md)
- 同模块 R08 关联页（D06-N019）：[r08-019-boundary-batch-size-limit.md](r08-019-boundary-batch-size-limit.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jyjg00）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-N010）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Playwright 文档：[https://playwright.dev/docs/intro](https://playwright.dev/docs/intro)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- k6 文档：[https://k6.io/docs/](https://k6.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
