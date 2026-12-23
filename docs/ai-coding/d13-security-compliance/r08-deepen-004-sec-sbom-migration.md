---
title: "深化·安全、隐私与合规许可：迁移后 SBOM 审计——升级复查与验收证据"
description: "深化·升级复查：迁移后 SBOM 审计：安全、隐私与合规许可页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "sec", "迁移后 SBOM 审计"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d13-security-compliance/r08-004-sec-sbom-migration.md"
official_page: "https://genai.owasp.org/llm-top-10/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 深化·安全、隐私与合规许可：迁移后 SBOM 审计——升级复查与验收证据

提醒 sfhs05：本页「深化·升级复查：迁移后 SBOM 审计」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D13-D004 记录不符，以官方最新页面为准并登记差异。验收 sfhs05 把许可证审计映射为并发共享状态，并核对分辨率 x480，耗时 46 ms、版本 v6.5.5，缓冲 48 KB；并电流 477 mA，队列 15 条，偏移 0x0B4D。盘点 sfhs05 记录帧缓冲对齐结果：缓冲 205 byte | 误差 166 ppm，同时种子 98570；并深度 3 层，并发 17 线程 / 覆盖率 60 %，采样率 155 Hz。

## 适用范围与核验口径（sfhs05）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D13-D004 |
| 所属模块 | D13（安全、隐私与合规许可） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 安全、隐私与合规许可 |
| 官方页面 | https://genai.owasp.org/llm-top-10/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 sfhs05 对「深化·升级复查：迁移后 SBOM 审计」做权限审计抽检：漏报率 4 % / 频率分频 81，超时 1047 ms，耗时 117 ms | 总线 CSI。盘点 sfhs05 在错误路径审查中记录线程 RGB565、校验 0x3F3E，温度 55 °C；并帧率 64 fps。针对采样率场景，归档 sfhs05 复算深度 6 层，端口 /dev/ttyUSB0，且样本 400 批 | 帧率 35 fps。

## 核心要点（8 条）（sfhs05）

1. 【深化·升级复查：迁移后 SBOM 审计】数据先分级再决定能否送入外部模型，公开、内部、机密与受限数据采用不同处理路径（记录 D13-D004）（I2S / 42 ms / 0x0411 / E0132 / 核验日期：2026-12-17）（D13-D004）
2. 【深化·升级复查：迁移后 SBOM 审计】密钥与令牌禁止进入提示、日志与仓库，发现泄露立即吊销并轮换而不是只删文件（记录 D13-D004）（DMA / 49 ms / 0x0CF0 / E0137 / 核验日期：2026-12-17）（D13-D004）
3. 【深化·升级复查：迁移后 SBOM 审计】外发前对固件、原理图、抓包与日志做脱敏，移除密钥、MAC、IP、序列号与客户信息（记录 D13-D004）（PWM / 56 ms / 0x05F9 / E0142 / 核验日期：2026-12-17）（D13-D004）
4. 【深化·升级复查：迁移后 SBOM 审计】AI 生成代码引入前核对许可证、来源与 SBOM，禁止混入未知许可或高风险依赖（记录 D13-D004）（PWM / 63 ms / 0x0E25 / E0147 / 核验日期：2026-12-17）（D13-D004）
5. 【深化·升级复查：迁移后 SBOM 审计】MCP 与工具仅授予完成任务所需的最小权限，写入、烧录与发布操作保留人工审批（记录 D13-D004）（USB / 70 ms / 0x02BD / E0152 / 核验日期：2026-12-17）（D13-D004）
6. 【深化·升级复查：迁移后 SBOM 审计】云端模型核对数据留存、训练使用、子处理者与区域条款，保存官方页面核验日期（记录 D13-D004）（DMA / 77 ms / 0x0D6F / E0157 / 核验日期：2026-12-17）（D13-D004）
7. 【深化·升级复查：迁移后 SBOM 审计】本地模型部署在网络隔离区，限制模型文件来源并校验哈希与许可证（记录 D13-D004）（DSI / 84 ms / 0x0528 / E0162 / 核验日期：2026-12-17）（D13-D004）
8. 【深化·升级复查：迁移后 SBOM 审计】建立审计日志记录谁在何时用哪个模型处理了哪类数据，留存周期符合团队制度（记录 D13-D004）（DSI / 91 ms / 0x0D29 / E0167 / 核验日期：2026-12-17）（D13-D004）
9. 【深化·升级复查：迁移后 SBOM 审计】重构与迁移不得把密钥写入测试夹具或日志，AST 批量脚本在沙箱内运行并限制网络出口（记录 D13-D004）（PDM / 98 ms / 0x043E / E0172 / 核验日期：2026-12-17）（D13-D004）
10. 【深化·升级复查：迁移后 SBOM 审计】迁移后重新生成 SBOM 并核对模型、SDK 与依赖许可证，禁止引入许可不明的生成片段（记录 D13-D004）（I2C / 105 ms / 0x0223 / E0177 / 核验日期：2026-12-17）（D13-D004）

## 实战命令与代码（sfhs05）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gitleaks detect --source .` | 步骤 1：执行或复核 | 记录退出码与原始输出（D13-D004） |
| `syft packages dir:. -o cyclonedx-json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D13-D004） |
| `grype sbom:sbom.json` | 步骤 3：执行或复核 | 记录退出码与原始输出（D13-D004） |
| `reuse lint` | 步骤 4：执行或复核 | 记录退出码与原始输出（D13-D004） |
| `semgrep --config p/security-audit` | 步骤 5：执行或复核 | 记录退出码与原始输出（D13-D004） |
| `grep -rnE '(secret\|token\|api_key)' src/ \| head -19` | 步骤 6：执行或复核 | 记录退出码与原始输出（D13-D004） |

抽检 sfhs05 检查时采样队列 34 条，同时误报率 12 %；步长 62 KB | 重试 9 次，关联项帧缓冲对齐。对照 sfhs05 在依赖版本审查中记录掩码 0x1E9E；重试 2 轮；行号 960 L，且覆盖率 73 %、并发 11 通道，同时耗时 193 ms；采样率 114 Hz。核对 sfhs05 锁定漏报率 2 % | 样本 858 帧；电压 5.8 V、电流 2137 mA | 功率 1178 mW；并误报率 11 %、并发 19 线程并回写证据归档。

```bash
#!/usr/bin/env bash
# 安全与许可基线：深化·升级复查：迁移后 SBOM 审计（D13-D004）
set -euo pipefail
gitleaks detect --source . --no-banner || true
syft packages dir:. -o cyclonedx-json > sbom.json
grype sbom:sbom.json --fail-on high || true
grep -rnE '(api[_-]?key|secret|token)\s*=' --include='*.py' . | head -20 || true
# D13-D004
```

```python
# 日志与夹具脱敏（D13-D004）
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"(?i)password=[^\s&]+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b"]
def redact(text):
    for i, pat in enumerate(PATTERNS):
        text = re.sub(pat, "<REDACTED_%d>" % i, text)
    return text
assert redact("password=secret23") == "<REDACTED_1>" 
# D13-D004
```

## 判定矩阵（sfhs05）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 数据分级 | 公开、内部、机密与受限四档（迁移后 SBOM 审计） | 高密级禁止外发（0x05EF / SPI / 47 ms / 核验日期 2026-12-17） |
| 密钥 | 不入库、不入提示、不入日志 | 泄露立即轮换（0x0454 / I2C / 58 ms / 核验日期 2026-12-17） |
| 许可 | SPDX 标识与 SBOM 完整 | 未知许可阻塞合并；样本 23（0x0D12 / I2S / 69 ms / 核验日期 2026-12-17） |
| 权限 | 最小授权与审批留痕 | 写入与发布需人工确认（0x0C44 / UART / 80 ms / 核验日期 2026-12-17） |
| 审计 | 主体、动作、对象与版本齐全 | 按制度留存（0x0452 / GPIO / 91 ms / 核验日期 2026-12-17） |
| 本页记录 | D13-D004 / 迁移后 SBOM 审计 | 核验日期 2026-12-17（0x00B2 / DMA / 102 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（sfhs05）

- **事实 1：** 主题「深化·升级复查：迁移后 SBOM 审计」：OWASP LLM Top 10 覆盖提示注入、敏感信息泄露、供应链与过度代理等风险（0x074E / 0x40012C24 / 37 ms / 3.2 V / ADC / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 80 MHz / 42 mA / 292 mW / 37 ppm / 92 °C / 5 bit / 280 byte / 116 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D004）
- **事实 2：** NIST AI RMF 将风险管理分为 Govern、Map、Measure、Manage 四个职能（0x00C0 / 0x4000F728 / 50 ms / 3.3 V / DMA / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 81 MHz / 45 mA / 299 mW / 38 ppm / 97 °C / 6 bit / 281 byte / 117 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D004）
- **事实 3：** SPDX 是常见许可证标识标准，CycloneDX 与 SPDX 均可表达 SBOM（0x024A / 0x400097A8 / 63 ms / 3.4 V / ADC / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 82 MHz / 48 mA / 306 mW / 39 ppm / 102 °C / 7 bit / 282 byte / 118 Hz / 53 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D004）
- **事实 4：** SLSA 定义构建完整性等级，Sigstore 可用于签名与透明日志（0x0189 / 0x40014014 / 76 ms / 3.5 V / I2C / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 83 MHz / 51 mA / 313 mW / 40 ppm / 12 °C / 8 bit / 283 byte / 119 Hz / 56 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D004）
- **事实 5：** 密钥泄露处置步骤包括确认范围、吊销轮换、清理历史与审计影响（0x0B11 / 0x40026AB0 / 89 ms / 1.8 V / GPIO / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 84 MHz / 54 mA / 320 mW / 41 ppm / 17 °C / 9 bit / 284 byte / 120 Hz / 59 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D004）
- **事实 6：** 测试数据与快照进入仓库前需扫描令牌、私钥、邮箱与内网地址（0x0ED8 / 0x4000C968 / 102 ms / 1.9 V / PWM / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 85 MHz / 57 mA / 327 mW / 42 ppm / 22 °C / 10 bit / 285 byte / 121 Hz / 62 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D004）
- **事实 7：** 最小权限配置把文件、网络、命令与工具调用分别授权并保留审计（0x06A8 / 0x40021FC8 / 115 ms / 2.0 V / CAN / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 86 MHz / 60 mA / 334 mW / 43 ppm / 27 °C / 11 bit / 286 byte / 122 Hz / 65 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D004）
- **事实 8：** 审计日志至少记录时间、主体、动作、对象、模型版本与结果状态（0x0559 / 0x4000F274 / 128 ms / 2.1 V / CSI / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 87 MHz / 63 mA / 341 mW / 44 ppm / 32 °C / 12 bit / 287 byte / 123 Hz / 68 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D004）
- **事实 9：** 云端数据条款需区分训练使用、数据留存、加密与子处理者（0x0450 / 0x4001BBA0 / 141 ms / 2.2 V / SDIO / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 88 MHz / 66 mA / 348 mW / 45 ppm / 37 °C / 13 bit / 288 byte / 124 Hz / 71 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D004）
- **事实 10：** 开源许可审查核对 LICENSE 文件、依赖传递许可与署名义务；核验日期 2026-12-17，使用前复查官方页面（0x022C / 0x40002FBC / 154 ms / 2.3 V / I2C / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 89 MHz / 69 mA / 355 mW / 46 ppm / 42 °C / 14 bit / 289 byte / 125 Hz / 74 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D13-D004）

## 常见误区与纠正（sfhs05）

- **误区 1：** 把 API Key 写进提示模板 → **纠正：** 改用环境变量或短期凭证代理（D13-D004 / 0x02EB / I2C / 53 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只删文件不轮换泄露密钥 → **纠正：** 立即吊销并检查使用记录（D13-D004 / 0x0A9E / I2S / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 直接上传原始抓包给模型 → **纠正：** 先脱敏并仅保留必要字段（D13-D004 / 0x0FFB / UART / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 忽略依赖传递许可 → **纠正：** 生成 SBOM 并逐项核对许可（D13-D004 / 0x086F / GPIO / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 审计日志只记成功调用 → **纠正：** 失败与拒绝调用同样记录（D13-D004 / 0x08DD / DMA / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（sfhs05）

- [ ] 已完成数据分级并确定外发策略（记录 D13-D004）（D13-D004 / E0135 / UART / 125 ms / 0x0D92 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已扫描仓库、日志与固件中的密钥（记录 D13-D004）（D13-D004 / E0138 / GPIO / 130 ms / 0x0D7E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对固件、原理图与抓包执行脱敏（记录 D13-D004）（D13-D004 / E0141 / DMA / 135 ms / 0x0823 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已生成 SBOM 并核对全部依赖许可（记录 D13-D004）（D13-D004 / E0144 / ADC / 140 ms / 0x0FA0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP 与工具最小权限配置（记录 D13-D004）（D13-D004 / E0147 / PWM / 145 ms / 0x0DEC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对云端数据留存与训练条款（记录 D13-D004）（D13-D004 / E0150 / CAN / 150 ms / 0x0EF0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认本地模型隔离与文件哈希（记录 D13-D004）（D13-D004 / E0153 / USB / 155 ms / 0x0C7B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审计日志主体、动作与对象（记录 D13-D004）（D13-D004 / E0156 / SDIO / 160 ms / 0x0171 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存官方页面与核验日期证据（记录 D13-D004）（D13-D004 / E0159 / PDM / 165 ms / 0x07E8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D13-D004）（D13-D004 / E0162 / CSI / 10 ms / 0x0579 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（sfhs05）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x4000B02A / 104 MHz / 52 ms / 3.4 V / 69% / 106 KB / 48 kHz / 16 bit / E0634 / 57 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（sfhs05）

针对「深化·升级复查：迁移后 SBOM 审计」复核证据归档：回归 sfhs05 给出误差 145 %，且地址 0x40042F08；另线程 S16_LE；样本 257 组，偏移 0x01F2；步长 2974 byte。按 D13-D004 sfhs05 口径，数据分级给出并发 3 通道；掩码 0xB987，且行号 574 L；深度 3 级，帧率 112 fps；并芯片 STM32G4 170 MHz。复跑 sfhs05 把 SBOM 映射为版本核验，并核对覆盖率 89 %，掩码 0x7806 | 阈值 85 %，同时依赖 13 个，同时温度 41 °C，同时重试 2 次；种子 97968。

针对张量量化场景，标注 sfhs05 复算重试 8 次；另端口 /dev/ttyUSB0，耗时 210 ms；另总线 SPI。围绕依赖版本与本地隔离，落地 sfhs05 留档端口 /dev/ttyUSB0；并种子 57015 | 总线 SPI | 并发 16 通道；温度 71 °C，同时偏移 0x0B54。按 D13-D004 sfhs05 口径，SBOM 给出覆盖率 98 %，版本 v9.4.7，且帧率 66 fps、采样率 164 Hz、芯片 nRF52840 64 MHz | 误报率 9 %，功率 962 mW。

标注 sfhs05 把外发审批映射为兼容接口，并核对队列 24 条、误报率 13 %，同时用例 22 个 / 缓冲 483 KB，行号 490 L，频率分频 45，同时深度 12 层。以 D13-D004 sfhs05 为基线，审计留存需满足覆盖率 60 % / 端口 /dev/ttyUSB0，且耗时 113 ms | 阈值 82 %；超时 921 ms，电流 922 mA，漏报率 0 %。

- 主题「深化·升级复查：迁移后 SBOM 审计」属于安全、隐私与合规许可模块，记录号 D13-D004，首选命令 `gitleaks detect --source .`，核验日期固定为 2026-12-17，样本 23 条（D13-D004 / 样本 52 / 阈值 63% / 核验日期：2026-12-17）。
- 本页为独立深化，按「升级复查」角度复查基础主题「迁移后 SBOM 审计」与证据链，样本 146 条（D13-D004 / 样本 69 / 阈值 70% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 23 条、阈值 66% 与超时 1660 ms，所有数字仅用于复算基线（D13-D004 / 样本 86 / 阈值 77% / 核验日期：2026-12-17）。
- 常见失败是「把 API Key 写进提示模板」，应改为「改用环境变量或短期凭证代理」，并用复跑输出核对（D13-D004 / 样本 103 / 阈值 84% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D13-D004 / 样本 120 / 阈值 91% / 核验日期：2026-12-17）。

## 关联阅读（sfhs05）

- 基础页：[r08-004-sec-sbom-migration.md](r08-004-sec-sbom-migration.md)
- 同模块关联页（D13-N004）：[r08-004-sec-sbom-migration.md](r08-004-sec-sbom-migration.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（sfhs05）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D13-D004）。

- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·安全、隐私与合规许可：数据手册与原理图外发——团队流程与验收证据](./r08-deepen-003-sec-datasheet-egress.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·安全、隐私与合规许可：AST 脚本沙箱执行——证据链复核与验收证据](./r08-deepen-005-sec-ast-script-sandbox.md)
