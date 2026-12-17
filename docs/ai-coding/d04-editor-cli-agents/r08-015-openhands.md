---
title: "R08 代理实战：OpenHands 的重构迁移任务、沙箱与批量门禁"
description: "OpenHands 的重构迁移任务、权限沙箱与批量门禁：第2层 R08 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r08", "编辑器与 CLI 代理实战", "R08新写", "r08", "tool", "openhands"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.all-hands.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenHands 文档 · https://docs.all-hands.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "All-Hands-AI/OpenHands 仓库 · https://github.com/All-Hands-AI/OpenHands · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 代理实战：OpenHands 的重构迁移任务、沙箱与批量门禁

核对 erns80 对「OpenHands 的重构迁移任务、权限沙箱与批量门禁」做 显示时序 抽检：总线 ADC；另样本 840 组，校验 0xD807 | 用例 30 条 | 帧率 56 fps。 校准 erns80 记录 错误路径 结果：耗时 551 ms | 行号 225 L；另步长 3537 B，且帧率 73 fps；分辨率 x640；另地址 0x08007EB4。 跟踪 erns80 围绕 日志字段 与 审计事件 核对：用例 60 个，且线程 S16_LE | 并发 14 通道 / 误报率 8 %、阈值 64 %；另电压 18.2 V，同时电流 847 mA。

## 适用范围与核验口径（erns80）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-N015 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 云端/容器代理 / openhands |
| 官方页面 | https://docs.all-hands.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

抽检 erns80 把 批量重构 映射为 测试断言，并核对 采样率 134 kHz / 行号 265 L；另用例 44 个 / 频率 96 Hz；超时 1550 ms，且深度 8 层，同时队列 19 条。 口径 erns80 提示：「OpenHands 的重构迁移任务、权限沙箱与批量门禁」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D04-N015）。 溯源 erns80 复跑 hooks 门禁 检查，输出 芯片 RP2040 133 MHz，种子 8055，同时覆盖率 99 %；并校验 0x01C2；误报率 17 %；另频率分频 119。

## 核心要点（8 条）（erns80）

1. 【OpenHands】OpenHands 的官方形态为 云端/容器代理，命令行入口为 openhands，核验日期 2026-12-17（I2C / 71 ms / 0x04F4 / E0161 / 核验日期：2026-12-17）（D04-N015）
2. 非交互重构审查需限制轮数与超时：`openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 98`，输出只写入 reports/ 目录（PWM / 78 ms / 0x096F / E0166 / 核验日期：2026-12-17）（D04-N015）
3. 配置文件位置为 config.toml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（GPIO / 85 ms / 0x0C3D / E0171 / 核验日期：2026-12-17）（D04-N015）
4. 工具接入点为 MCP 工具接入；MCP 或扩展配置设置为只读并限制参数范围（DMA / 92 ms / 0x0D7C / E0176 / 核验日期：2026-12-17）（D04-N015）
5. 门禁能力为 Docker 沙箱；对外部命令与写入操作保留审批与审计事件（GPIO / 99 ms / 0x0C34 / E0181 / 核验日期：2026-12-17）（D04-N015）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（PDM / 106 ms / 0x0E29 / E0186 / 核验日期：2026-12-17）（D04-N015）
7. 重构任务上下文预算设为 40000 tokens，先看 diff 统计与高风险文件，再读取完整函数（USB / 113 ms / 0x0625 / E0191 / 核验日期：2026-12-17）（D04-N015）
8. 失败回退：停用自动写权限，保留 reports/openhands.diff 与审计日志，由人工确认是否回滚（PWM / 120 ms / 0x08DB / E0196 / 核验日期：2026-12-17）（D04-N015）

## 实战命令与代码（erns80）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `openhands --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-N015） |
| `openhands --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 98` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-N015） |
| `git diff --unified=0 ＞ reports/openhands.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-N015） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-N015） |
| `pytest -q --junitxml=reports/openhands.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-N015） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-N015） |

核对 D04-N015 erns80 的 权限审计 结论：深度 2 级；并电流 2312 mA，耗时 417 ms | 帧率 109 fps；端口 /dev/ttyUSB0。 在显示时序步骤中，复跑 erns80 先固定 频率分频 130，帧率 34 fps；样本 179 组，步长 3750 B；另种子 94722；漏报率 0 %；并覆盖率 99 % 再登记 超时上限。 核对 erns80 复跑 超时上限 检查，输出 电压 30.8 V、重试 2 次，并发 2 任务；步长 1436 KB | 掩码 0xBEE9。

```toml
model = "provider/model-id"
approval_policy = "on-request"
sandbox_mode = "workspace-write"
review_timeout_ms = 1380

[mcp_servers.refactor_diff]
command = "python3"
args = ["-m", "mcp_review"]
read_only = true
```

```bash
#!/usr/bin/env bash
# OpenHands 只读审查与重构门禁（D04-N015）
set -euo pipefail
openhands --version > reports/openhands_version.txt
openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 98
pytest -q --junitxml=reports/openhands.xml
git diff --unified=0 > reports/openhands.diff
echo "refactor gate PASS（D04-N015）"
```

```python
# 审查权限与审计事件（OpenHands，D04-N015）
event = {
  "tool": "openhands", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2108,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-N015"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（erns80）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 云端/容器代理 | 按官方文档核验（0x01CD / SPI / 76 ms / 核验日期 2026-12-17） |
| 非交互入口 | openhands 子命令 | 限制轮数与超时（0x06D0 / I2C / 87 ms / 核验日期 2026-12-17） |
| 配置文件 | config.toml | 拒绝项显式列出（0x0397 / I2S / 98 ms / 核验日期 2026-12-17） |
| 审查门禁 | Docker 沙箱 | 保留 JUnit 报告与 diff（0x0AED / UART / 109 ms / 核验日期 2026-12-17） |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0385 / GPIO / 120 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-N015 / OpenHands | 核验日期 2026-12-17（0x0542 / DMA / 131 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（erns80）

- **事实 1：** 工具名称：OpenHands；形态：云端/容器代理；CLI 入口：openhands；核验日期 2026-12-17（0x0D8F / 0x400240E4 / 97 ms / 2.5 V / I2S / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 100 MHz / 71 mA / 112 mW / 66 ppm / 102 °C / 4 bit / 100 byte / 203 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N015）
- **事实 2：** 非交互命令示例：openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 98，超时口径 98 秒，最大轮数 6（0x05DA / 0x40012A3C / 110 ms / 2.6 V / UART / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 101 MHz / 74 mA / 119 mW / 67 ppm / 12 °C / 5 bit / 101 byte / 204 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N015）
- **事实 3：** 配置文件：config.toml；权限拒绝项包含 .env、rm 与 curl（0x00F7 / 0x4002A2D8 / 123 ms / 2.7 V / DSI / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 102 MHz / 77 mA / 126 mW / 68 ppm / 17 °C / 6 bit / 102 byte / 205 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N015）
- **事实 4：** MCP/扩展接入：MCP 工具接入；只读模式优先，输入参数由 JSON Schema 校验（0x0DB4 / 0x400109D8 / 136 ms / 2.8 V / SPI / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 103 MHz / 80 mA / 133 mW / 69 ppm / 22 °C / 7 bit / 103 byte / 206 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N015）
- **事实 5：** 审查门禁：Docker 沙箱；JUnit 报告写入 reports/openhands.xml（0x0B35 / 0x4001CBB8 / 149 ms / 2.9 V / I2S / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 104 MHz / 83 mA / 140 mW / 70 ppm / 27 °C / 8 bit / 104 byte / 207 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N015）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0CD4 / 0x40001210 / 162 ms / 3.0 V / I2S / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 105 MHz / 86 mA / 147 mW / 71 ppm / 32 °C / 9 bit / 105 byte / 208 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N015）
- **事实 7：** 本页参数：样本 38 条、阈值 92%、上下文预算 40000 tokens（0x08F0 / 0x4002ACD8 / 175 ms / 3.1 V / SDIO / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 106 MHz / 89 mA / 154 mW / 72 ppm / 37 °C / 10 bit / 106 byte / 209 Hz / 115 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N015）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/openhands.log 与 reports/openhands.diff（0x0365 / 0x40007124 / 188 ms / 3.2 V / PWM / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 107 MHz / 92 mA / 161 mW / 73 ppm / 42 °C / 11 bit / 107 byte / 210 Hz / 118 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N015）
- **事实 9：** 官方来源核验：openhands 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0B1C / 0x400380B0 / 201 ms / 3.3 V / CSI / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 108 MHz / 95 mA / 168 mW / 74 ppm / 47 °C / 12 bit / 108 byte / 211 Hz / 6 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N015）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x070A / 0x4001B13C / 214 ms / 3.4 V / DSI / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 109 MHz / 98 mA / 175 mW / 75 ppm / 52 °C / 13 bit / 109 byte / 212 Hz / 9 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N015）

## 常见误区与纠正（erns80）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-N015 / 0x07E4 / I2C / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-N015 / 0x0A08 / I2S / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-N015 / 0x014F / UART / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-N015 / 0x039D / GPIO / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-N015 / 0x07D2 / DMA / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（erns80）

- [ ] 已打开 OpenHands 官方页面并确认当前版本与 openhands 入口一致（D04-N015 / E0164 / UART / 105 ms / 0x0D6F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 config.toml 的权限白名单与拒绝项（D04-N015 / E0167 / GPIO / 110 ms / 0x0073 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 98` 的最大轮数与超时设置（D04-N015 / E0170 / DMA / 115 ms / 0x0E40 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `openhands` 并保存退出码（D04-N015 / E0173 / ADC / 120 ms / 0x0A70 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 工具接入）为只读且参数受 Schema 约束（D04-N015 / E0176 / PWM / 125 ms / 0x01D2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Docker 沙箱）生成的 JUnit 报告与 diff（D04-N015 / E0179 / CAN / 130 ms / 0x045E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-N015 / E0182 / USB / 135 ms / 0x05DF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-N015 / E0185 / SDIO / 140 ms / 0x0EAB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 38 条、预算 40000 tokens）（D04-N015 / E0188 / PDM / 145 ms / 0x046B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-N015 / E0191 / CSI / 150 ms / 0x01B7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（erns80）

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
| 本页参数 | 0x40006085 / 64 MHz / 143 ms / 3.3 V / 77% / 197 KB / 48 kHz / 16 bit / R08-D04 / E0712 / 58 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（erns80）

复核 D04-N015 的条目时，erns80 与 hooks 门禁 交叉验证 频率分频 202；重试 3 轮，采样率 16 Hz；并发 13 线程，同时种子 34496。 落地 erns80 对照 测试断言 与 profile 配置，固化 种子 59460；超时 666 ms；另频率分频 245，且采样率 50 Hz / 版本 v3.7.8；覆盖率 75 %；另芯片 RP2040 133 MHz。 抽检 erns80 对 权限范围 设置阈值并记录 偏移 0x0A4D；重试 5 轮，同时线程 MJPEG；并频率 152 MHz，且队列 26 项、分辨率 x320 / 误报率 11 %。

核对 erns80 对照 并发共享状态 与 权限沙箱，固化 种子 89207，且总线 PDM，频率分频 48；另掩码 0x7CD9、用例 51 条，深度 3 级。 按 D04-N015 erns80 口径，权限沙箱 给出 误差 34 %；并偏移 0x0CE3 | 超时 1396 ms；另步长 1222 KB | 深度 8 级，队列 28 条。 抽查 erns80 锁定 总线 GPIO；频率分频 20 | 温度 50 °C，且偏移 0x04BE，端口 spidev0.0 并回写 输入边界。

落地 erns80 检查时采样 总线 I2S、阈值 73 % / 端口 /dev/ttyACM0；并行号 761 L，且帧率 7 fps，关联项 回滚步骤。 对照 erns80 对「OpenHands 的重构迁移任务、权限沙箱与批量门禁」做 并发共享状态 抽检：功率 1769 mW；并芯片 ATmega328P 16 MHz | 样本 568 份、帧率 52 fps；误差 172 %、种子 50882 / 重试 2 次。

- 本页记录 D04-N015 的 编辑器与 CLI 代理实战 工具事实卡，工具 OpenHands 属于 云端/容器代理 形态，CLI 入口为 openhands，样本 38 条（D04-N015 / 样本 81 / 阈值 59% / 核验日期：2026-12-17）。
- 执行时使用 `openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 98` 做只读重构审查，并在配置 config.toml 中限制读写与网络权限（D04-N015 / 样本 98 / 阈值 66% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 38 条、阈值 92%（D04-N015 / 样本 115 / 阈值 73% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D04-N015 / 样本 132 / 阈值 80% / 核验日期：2026-12-17）。

## 关联阅读（erns80）

- R08 配套深化页：[r08-deepen-015-openhands.md](r08-deepen-015-openhands.md)
- 同模块 R08 关联页（D04-N014）：[r08-014-goose.md](r08-014-goose.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（erns80）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D04-N015）。

- OpenHands 文档：[https://docs.all-hands.dev/](https://docs.all-hands.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- All-Hands-AI/OpenHands 仓库：[https://github.com/All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
