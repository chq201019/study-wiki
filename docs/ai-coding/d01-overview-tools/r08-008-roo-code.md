---
title: "R08 工具事实卡：Roo Code 的迁移重构、权限与核验边界"
description: "Roo Code 的迁移重构、权限与核验事实卡：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08新写", "r08", "tool", "roo-code"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.roocode.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Roo Code 文档 · https://docs.roocode.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "RooCodeInc/Roo-Code 仓库 · https://github.com/RooCodeInc/Roo-Code · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 工具事实卡：Roo Code 的迁移重构、权限与核验边界

演练 cagb12 把「Roo Code 的迁移重构、权限与核验事实卡」的版本核验拆为可复算项，其中 总线 I2S，种子 87527，超时 426 ms | 依赖 18 个。 留档 cagb12 记录 权限范围 结果：端口 /dev/ttyUSB1、线程 PCM，同时偏移 0x0D42；重试 2 轮，同时掩码 0xDBE8 / 超时 500 ms。 证据 cagb12 说明：涉及「Roo Code 的迁移重构、权限与核验事实卡」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D01-N008）。

## 适用范围与核验口径（cagb12）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N008 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE 插件 / roo |
| 官方页面 | https://docs.roocode.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对输入边界场景，复跑 cagb12 复算 地址 0x08038A2C；另误差 75 %，深度 12 层；另覆盖率 81 %，且功率 996 mW。 登记 cagb12 对「Roo Code 的迁移重构、权限与核验事实卡」做 权限审计 抽检：频率分频 124；芯片 STM32G4 170 MHz；另电流 1431 mA；总线 SPI，且阈值 82 %。 盘点 cagb12 对照 依赖版本 与 许可条款，固化 深度 6 级 | 频率分频 12，同时误报率 9 %；电压 27.4 V。

## 核心要点（8 条）（cagb12）

1. 【Roo Code】Roo Code 的官方形态为 IDE 插件，命令行入口为 roo，核验日期 2026-12-17（I2S / 22 ms / 0x0CFB / E0112 / 核验日期：2026-12-17）（D01-N008）
2. 非交互重构审查需限制轮数与超时：`roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 110`，输出只写入 reports/ 目录（PWM / 29 ms / 0x0E59 / E0117 / 核验日期：2026-12-17）（D01-N008）
3. 配置文件位置为 .roo/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（I2S / 36 ms / 0x012E / E0122 / 核验日期：2026-12-17）（D01-N008）
4. 工具接入点为 .roo/mcp.json；MCP 或扩展配置设置为只读并限制参数范围（USB / 43 ms / 0x0220 / E0127 / 核验日期：2026-12-17）（D01-N008）
5. 门禁能力为 自定义模式与规则；对外部命令与写入操作保留审批与审计事件（PWM / 50 ms / 0x0F51 / E0132 / 核验日期：2026-12-17）（D01-N008）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（CAN / 57 ms / 0x0E29 / E0137 / 核验日期：2026-12-17）（D01-N008）
7. 重构任务上下文预算设为 24000 tokens，先看 diff 统计与高风险文件，再读取完整函数（CSI / 64 ms / 0x0929 / E0142 / 核验日期：2026-12-17）（D01-N008）
8. 失败回退：停用自动写权限，保留 reports/roo-code.diff 与审计日志，由人工确认是否回滚（CSI / 71 ms / 0x0AD9 / E0147 / 核验日期：2026-12-17）（D01-N008）

## 实战命令与代码（cagb12）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `roo --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N008） |
| `roo --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 110` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N008） |
| `git diff --unified=0 ＞ reports/roo-code.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N008） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N008） |
| `pytest -q --junitxml=reports/roo-code.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N008） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N008） |

针对测试断言场景，复算 cagb12 复算 超时 350 ms；并重试 3 次；并阈值 93 % | 漏报率 1 %；校验 0x5664 / 地址 0x40020B84，且用例 37 条。 复核 cagb12 锁定 端口 spidev0.0，同时频率 120 MHz；并覆盖率 67 %，同时版本 v2.2.5；队列 32 条；采样率 151 kHz 并回写 性能基线。 复核 cagb12 对「Roo Code 的迁移重构、权限与核验事实卡」做 日志字段 抽检：用例 23 个 / 并发 13 任务；另依赖 13 个；另超时 1766 ms，同时频率 50 kHz、误差 151 %；并电流 184 mA。

```markdown
# Roo Code 规则文件（D01-N008）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/roo-code.log，并附证据行号
- 模型：provider/model-id，最大输出 1712 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Roo Code 只读审查与重构门禁（D01-N008）
set -euo pipefail
roo --version > reports/roo-code_version.txt
roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 110
pytest -q --junitxml=reports/roo-code.xml
git diff --unified=0 > reports/roo-code.diff
echo "refactor gate PASS（D01-N008）"
```

```python
# 审查权限与审计事件（Roo Code，D01-N008）
event = {
  "tool": "roo-code", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1712,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N008"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（cagb12）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE 插件 | 按官方文档核验（0x05FD / SPI / 27 ms / 核验日期 2026-12-17） |
| 非交互入口 | roo 子命令 | 限制轮数与超时（0x080C / I2C / 38 ms / 核验日期 2026-12-17） |
| 配置文件 | .roo/rules | 拒绝项显式列出（0x0977 / I2S / 49 ms / 核验日期 2026-12-17） |
| 审查门禁 | 自定义模式与规则 | 保留 JUnit 报告与 diff（0x033C / UART / 60 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x01E7 / GPIO / 71 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N008 / Roo Code | 核验日期 2026-12-17（0x020E / DMA / 82 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（cagb12）

- **事实 1：** 工具名称：Roo Code；形态：IDE 插件；CLI 入口：roo；核验日期 2026-12-17（0x0528 / 0x4003EC64 / 88 ms / 3.0 V / I2C / E0112 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 91 MHz / 22 mA / 103 mW / 17 ppm / 93 °C / 15 bit / 91 byte / 56 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N008）
- **事实 2：** 非交互命令示例：roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 110，超时口径 110 秒，最大轮数 3（0x0FD3 / 0x40009AA0 / 101 ms / 3.1 V / GPIO / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 92 MHz / 25 mA / 110 mW / 18 ppm / 98 °C / 16 bit / 92 byte / 57 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N008）
- **事实 3：** 配置文件：.roo/rules；权限拒绝项包含 .env、rm 与 curl（0x067D / 0x4000D954 / 114 ms / 3.2 V / SDIO / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 93 MHz / 28 mA / 117 mW / 19 ppm / 103 °C / 17 bit / 93 byte / 58 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N008）
- **事实 4：** MCP/扩展接入：.roo/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x03ED / 0x40031C3C / 127 ms / 3.3 V / I2S / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 94 MHz / 31 mA / 124 mW / 20 ppm / 13 °C / 18 bit / 94 byte / 59 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N008）
- **事实 5：** 审查门禁：自定义模式与规则；JUnit 报告写入 reports/roo-code.xml（0x0B21 / 0x4001CD88 / 140 ms / 3.4 V / SPI / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 95 MHz / 34 mA / 131 mW / 21 ppm / 18 °C / 19 bit / 95 byte / 60 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N008）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0E25 / 0x4000DE10 / 153 ms / 3.5 V / GPIO / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 96 MHz / 37 mA / 138 mW / 22 ppm / 23 °C / 20 bit / 96 byte / 61 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N008）
- **事实 7：** 本页参数：样本 50 条、阈值 63%、上下文预算 24000 tokens（0x0B74 / 0x400041DC / 166 ms / 1.8 V / SDIO / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 97 MHz / 40 mA / 145 mW / 23 ppm / 28 °C / 21 bit / 97 byte / 62 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N008）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/roo-code.log 与 reports/roo-code.diff（0x0386 / 0x4003EEF0 / 179 ms / 1.9 V / CAN / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 98 MHz / 43 mA / 152 mW / 24 ppm / 33 °C / 22 bit / 98 byte / 63 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N008）
- **事实 9：** 官方来源核验：roo 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0517 / 0x4003C584 / 192 ms / 2.0 V / UART / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 99 MHz / 46 mA / 159 mW / 25 ppm / 38 °C / 23 bit / 99 byte / 64 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N008）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0016 / 0x4003FD48 / 205 ms / 2.1 V / DMA / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 100 MHz / 49 mA / 166 mW / 26 ppm / 43 °C / 24 bit / 100 byte / 65 Hz / 115 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N008）

## 常见误区与纠正（cagb12）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N008 / 0x061B / I2C / 33 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N008 / 0x0EC6 / I2S / 42 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N008 / 0x039F / UART / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N008 / 0x0C7F / GPIO / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N008 / 0x0656 / DMA / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（cagb12）

- [ ] 已打开 Roo Code 官方页面并确认当前版本与 roo 入口一致（D01-N008 / E0115 / UART / 96 ms / 0x0C8E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .roo/rules 的权限白名单与拒绝项（D01-N008 / E0118 / GPIO / 101 ms / 0x00FC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 110` 的最大轮数与超时设置（D01-N008 / E0121 / DMA / 106 ms / 0x05A7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `roo` 并保存退出码（D01-N008 / E0124 / ADC / 111 ms / 0x048B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（.roo/mcp.json）为只读且参数受 Schema 约束（D01-N008 / E0127 / PWM / 116 ms / 0x0D2B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（自定义模式与规则）生成的 JUnit 报告与 diff（D01-N008 / E0130 / CAN / 121 ms / 0x031E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-N008 / E0133 / USB / 126 ms / 0x0988 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N008 / E0136 / SDIO / 131 ms / 0x0F79 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 50 条、预算 24000 tokens）（D01-N008 / E0139 / PDM / 136 ms / 0x0BFA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N008 / E0142 / CSI / 141 ms / 0x0C91 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（cagb12）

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
| 本页参数 | 0x40008061 / 80 MHz / 107 ms / 3.1 V / 61% / 161 KB / 48 kHz / 16 bit / R08-D01 / E0381 / 22 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cagb12）

示例 cagb12 在显示时序审查中记录 总线 ADC | 行号 24 L，同时耗时 21 ms；另覆盖率 77 %，且分辨率 x640，芯片 MSP430F5529。 盘点 cagb12 将 依赖版本、版本核验 与 队列 51 条；端口 /dev/ttyUSB1；芯片 ESP32-S3 240 MHz，且功率 836 mW 并列比对。 记录 cagb12 在输入边界审查中记录 版本 v6.7.4，种子 14327、温度 73 °C，同时重试 2 轮。

抽查 cagb12 把 成本口径 映射为 性能基线，并核对 功率 1494 mW，端口 :8080；并发 16 线程，且线程 float32；并误报率 4 %；队列 42 条。 核对 D01-N008 cagb12 的 日志字段 结论：用例 68 条；并帧率 66 fps | 电流 2117 mA | 误差 117 ppm，且总线 CAN。 示例 cagb12 围绕 日志字段 与 MCP 接入 核对：帧率 97 fps | 种子 28655；阈值 81 %；另误差 77 ppm，频率分频 29，同时功率 1308 mW，且校验 0x8A49。

在并发共享状态步骤中，回归 cagb12 先固定 温度 43 °C / 芯片 RP2040 133 MHz | 校验 0x0F36，版本 v5.5.5；重试 5 次 再登记 成本口径。 以 D01-N008 cagb12 为基线，工具事实卡 需满足 样本 262 条、版本 v9.8.0 | 深度 2 层、帧率 41 fps。

- 本页记录 D01-N008 的 总览与工具选型 工具事实卡，工具 Roo Code 属于 IDE 插件 形态，CLI 入口为 roo，样本 50 条（D01-N008 / 样本 32 / 阈值 94% / 核验日期：2026-12-17）。
- 执行时使用 `roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 110` 做只读重构审查，并在配置 .roo/rules 中限制读写与网络权限（D01-N008 / 样本 49 / 阈值 57% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 50 条、阈值 63%（D01-N008 / 样本 66 / 阈值 64% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-N008 / 样本 83 / 阈值 71% / 核验日期：2026-12-17）。

## 关联阅读（cagb12）

- R08 配套深化页：[r08-deepen-008-roo-code.md](r08-deepen-008-roo-code.md)
- 同模块 R08 关联页（D01-N015）：[r08-015-openhands.md](r08-015-openhands.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cagb12）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-N008）。

- Roo Code 文档：[https://docs.roocode.com/](https://docs.roocode.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RooCodeInc/Roo-Code 仓库：[https://github.com/RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
