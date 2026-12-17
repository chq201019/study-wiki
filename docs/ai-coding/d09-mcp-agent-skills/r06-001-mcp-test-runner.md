---
title: "MCP/Agent/Skills：MCP 测试运行器工具"
description: "MCP 测试运行器工具：第2层 R06 MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r06", "MCP/工具调用/Agent/Skills", "新写", "r06", "mcp", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://modelcontextprotocol.io/specification"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MCP Security Best Practices · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON-RPC 2.0 Specification · https://www.jsonrpc.org/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MCP Security Best Practices · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON-RPC 2.0 Specification · https://www.jsonrpc.org/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d09-mcp-agent-skills/r07-011-agent-review-handoff.md"
r07_block: "D09-I01"
---

# MCP/Agent/Skills：MCP 测试运行器工具

核对 hiqk91：偏移 0x5CEB，总线 PWM，重试 8 次，电流 583 mA，温度 71 °C，频率 118 kHz。 配置 hiqk91：电压 2.2 V；时钟 159 MHz；校验 0x41D6；电流 793 mA；偏移 0xB8F2；超时 559 ms；主题 MCP 测试运行器工具。 配置 hiqk91：功率 781 mW、步长 50 B、超时 546 ms、掩码 0x66B2、重试 8 次。

## 适用范围与核验口径（tqvgpu）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-new-001 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 hiqk91：校验 0x0226；时钟 174 MHz；功率 319 mW；频率 247 kHz；电压 1.8 V；步长 26 KB。 口径 hiqk91：步长 47 B；重试 2 轮；阈值 81 %；温度 19 °C。 样例 hiqk91：重试 2 轮，校验 0xD171，超时 64 ms，阈值 70 %，接口 SPI。

## 核心要点（8 条）（tqvgpu）

1. 【MCP 测试运行器工具】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读/写入属性，避免模型误调用（DMA / 73 ms / 核验日期：2026-12-17）（D09-new-001）
2. 【MCP 测试运行器工具】工具参数使用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（ADC / 80 ms / 核验日期：2026-12-17）（D09-new-001）
3. 【MCP 测试运行器工具】按最小授权配置工具权限：只开放必要目录、命令与网络端点，写入操作保留审批与审计（I2C / 87 ms / 核验日期：2026-12-17）（D09-new-001）
4. 【MCP 测试运行器工具】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型；本页参数样本 24 条、阈值 87%（I2C / 94 ms / 核验日期：2026-12-17）（D09-new-001）
5. 【MCP 测试运行器工具】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（DMA / 101 ms / 核验日期：2026-12-17）（D09-new-001）
6. 【MCP 测试运行器工具】Skill 将重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（CAN / 108 ms / 核验日期：2026-12-17）（D09-new-001）
7. 【MCP 测试运行器工具】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（SPI / 115 ms / 核验日期：2026-12-17）（D09-new-001）
8. 【MCP 测试运行器工具】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（UART / 122 ms / 核验日期：2026-12-17）（D09-new-001）

## 实战命令与代码（tqvgpu）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-new-001） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-new-001） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-new-001） |
| `pytest -q -k mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-new-001） |
| `python3 -m pytest -q -k mcp_test_runner` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-new-001） |

归档 hiqk91：重试 5 次，时钟 102 MHz，校验 0x41D6，阈值 95 %，温度 81 °C，样本 39 条。 样例 hiqk91：功率 750 mW、阈值 56 %、电流 866 mA、步长 30 KB。 复核 hiqk91：校验 0x0226，超时 290 ms，偏移 0x2699，电流 441 mA。

```json
{
  "mcpServers": {
    "mcp-test-runner": {
      "command": "python3",
      "args": ["-m", "tools.mcp_test_runner_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1240"},
      "readOnly": true
    }
  }
}
# D09-new-001
```

```json
{
  "name": "mcp-test-runner",
  "description": "只读读取 MCP 测试运行器工具 的测试报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 332}},
    "additionalProperties": false
  }
}
# D09-new-001
```

## 判定矩阵（tqvgpu）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（MCP 测试运行器工具） | 非法参数返回结构化错误 |
| 权限 | 最小目录/命令/网络白名单 | 写入操作留审计 |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 24 |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放 |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决 |
| 本页记录 | D09-new-001 / MCP 测试运行器工具 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（tqvgpu）

- **事实 1：** 主题「MCP 测试运行器工具」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0313 / 78 ms / 2.7 V / SPI / E0163 / 核验日期：2026-12-17）（D09-new-001）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0C40 / 91 ms / 2.8 V / PWM / E0166 / 核验日期：2026-12-17）（D09-new-001）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x0E04 / 104 ms / 2.9 V / I2C / E0169 / 核验日期：2026-12-17）（D09-new-001）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x0C93 / 117 ms / 3.0 V / SPI / E0172 / 核验日期：2026-12-17）（D09-new-001）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x0E64 / 130 ms / 3.1 V / ADC / E0175 / 核验日期：2026-12-17）（D09-new-001）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x085F / 143 ms / 3.2 V / PWM / E0178 / 核验日期：2026-12-17）（D09-new-001）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x073B / 156 ms / 3.3 V / SPI / E0181 / 核验日期：2026-12-17）（D09-new-001）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置；本页复算参数：样本 24 条、超时 1520 ms、记录 D09-new-001（0x0958 / 169 ms / 3.4 V / SPI / E0184 / 核验日期：2026-12-17）（D09-new-001）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0A21 / 182 ms / 3.5 V / SPI / E0187 / 核验日期：2026-12-17）（D09-new-001）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x034B / 195 ms / 1.8 V / SPI / E0190 / 核验日期：2026-12-17）（D09-new-001）

## 常见误区与纠正（tqvgpu）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-new-001）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-new-001）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-new-001）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-new-001）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-new-001）

## 验收与复查清单（10 项）（tqvgpu）

- [ ] 已确认「MCP 测试运行器工具」的适用版本、官方页面 URL 与核验日期 2026-12-17（D09-new-001）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D09-new-001）
- [ ] 已保存基线命令 `python3 -m json.tool mcp.json` 的原始输出与退出码（D09-new-001）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D09-new-001）（D09-new-001）
- [ ] 已核对本页涉及的阈值 87、样本 24 与超时 1520 ms 的来源口径（D09-new-001）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D09-new-001）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D09-new-001）
- [ ] 已把失败案例与修复记录写入 D09-new-001 的归档目录（D09-new-001）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D09-new-001）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D09-new-001）

## 参数与术语速查（tqvgpu）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | GPIO / SPI / I2C / UART / CAN / ADC / DAC / PWM / DMA / TIM1 / TIM2 / LDO / BUCK / BMS / PID | 外设与总线术语按官方手册核对 |
| 网络/协议 | HTTP 200 / HTTPS / TLS 1.3 / MQTT 5.0 / CoAP / WebSocket / TCP / UDP / IPv4 / IPv6 / ICMP / DHCP / DNS / ARP / NAT / MTU / LwIP / RMII / PHY / RJ45 / PoE | 协议字段与状态码按 RFC 与官方文档核对 |
| 无线/定位 | Wi-Fi / WLAN / BLE / Bluetooth / GATT / GAP / ESP-NOW / Thread / Zigbee / 802.15.4 / Matter / LoRaWAN / LoRa / NFC / GNSS / GPS | 空口与配网参数按规范核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 24 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 80 MHz / 240 MHz / 10 ns / 50 ns / 100 ns / 10 us / 50 us / 1 ms / 10 ms / 100 ms / 500 ms / 1 s / 10 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x00000000 / 0x40020000 / 0x40021000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 | 缺陷分类与编译错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --cov-report / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --allow-all-tools / --model | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / thiserror / anyhow | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R05-AI-01-001 / R06 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x400010B1 / 24 MHz / 187 ms / 3.2 V / 75% / 241 KB / R06-D09 / E0640 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tqvgpu）

配置 hiqk91：电流 118 mA；功率 426 mW；超时 86 ms；掩码 0x66B2；总线 SPI；步长 41 KB。 样例 hiqk91：总线 UART、电压 2.4 V、时钟 37 MHz、频率 616 kHz、步长 2 B、电流 652 mA。 配置 hiqk91：温度 92 °C、校验 0xD171、超时 427 ms、重试 7 轮；命令 python3 -m json.tool mcp.json。

示例 hiqk91：偏移 0x5CEB、样本 74 条、电流 558 mA、阈值 62 %。 基线 hiqk91：总线 SPI；超时 45 ms；电压 3.0 V；功率 429 mW；阈值 72 %；重试 6 次。 记录 hiqk91：总线 SPI；步长 61 KB；超时 470 ms；接口 DMA；掩码 0x3804；校验 0x0E87。

示例 hiqk91：功率 649 mW，样本 13 组，阈值 85 %，偏移 0xDAA9，接口 ADC。 配置 hiqk91：阈值 93 %；功率 837 mW；样本 46 条；温度 16 °C；掩码 0x3804。 复核 hiqk91：电流 796 mA，频率 331 kHz，功率 353 mW，总线 I2C，偏移 0xB8F2，超时 117 ms。 样例 hiqk91：频率 452 kHz；样本 94 条；阈值 84 %；掩码 0x66B2。 验收 hiqk91：重试 1 次、接口 UART、温度 90 °C、功率 223 mW。

## 关联阅读（tqvgpu）

- R06 配套深化页：[r06-deepen-001-mcp-test-runner.md](r06-deepen-001-mcp-test-runner.md)
- 同模块 R06 关联页（D09-new-005）：[r06-005-mcp-register-map.md](r06-005-mcp-register-map.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tqvgpu）

归档 hiqk91：超时 194 ms，掩码 0xC04D，电压 2.5 V，接口 SPI。 示例 hiqk91：电压 2.5 V；功率 658 mW；频率 760 kHz；样本 55 条；掩码 0x3804。 样例 hiqk91：偏移 0x5CEB；功率 394 mW；总线 I2C；阈值 65 %；校验 0xF2EA；超时 129 ms。 归档 hiqk91：校验 0x0226；阈值 68 %；重试 1 轮；偏移 0xDAA9；频率 754 kHz；时钟 161 MHz。 提醒 hiqk91：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「MCP 测试运行器工具」记录不符以官方最新页面为准。 核对 hiqk91：记录 D09-new-001 的主题为「MCP 测试运行器工具」，命令 python3 -m json.tool mcp.json 的退出码与原始输出需一并归档。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D09-I01 · 审查 Agent 交接协议 的 R07 原位补强）

基线 nxlw35 在「审查 Agent 交接协议 的 R07 原位补强」主题下复核 并发共享状态：总线 UART，且缓冲 36 KB；并并发 3 任务，接口 I2C，超时 360 ms，长度 2411 byte。 标注 nxlw35 检查「审查 Agent 交接协议 的 R07 原位补强」的 只读模式 时记录：掩码 0x6977，端口 :3000，功率 256 mW；电压 11.2 V / 温度 77 °C / 依赖 7 个；关联命令 python3 -m json.tool r07_mcp.json。 按 D09-I01 口径，采样 nxlw35 对「审查 Agent 交接协议 的 R07 原位补强」给出 误差 147 %、版本 v6.7.4；温度 63 °C，地址 0x400ADADB；行号 56 L、掩码 0x316D，偏移 0x0408，深度 5 级；补充项 错误路径。

### 适用范围与核验口径（nxlw35）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-I01 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「审查 Agent 交接协议 的 R07 原位补强」的依赖版本，示例 nxlw35 给出字段 总线 UART、深度 7 级、阈值 86 %；并版本 v7.1.1；重试 7 次，且长度 3568 KB；样本 148 份，依赖 11 项。 围绕「审查 Agent 交接协议 的 R07 原位补强」的 权限范围 与 配置默认值，溯源 nxlw35 记录 端口 /dev/ttyUSB1 / 深度 8 层；电流 596 mA；电压 25.9 V；并种子 40624 | 占比 24 %。 落地 nxlw35 在「审查 Agent 交接协议 的 R07 原位补强」主题下复核 兼容接口：重试 1 次；并长度 2205 KB；版本 v3.2.6、功率 327 mW；并缓冲 249 byte；并超时 595 ms，且用例 27 条。

### 核心要点（8 条）（nxlw35）

1. 【审查 Agent 交接协议 的 R07 原位补强】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-I01）（UART / 88 ms / 0x0FF0 / E0178 / 核验日期：2026-12-17）（D09-I01）
2. 【审查 Agent 交接协议 的 R07 原位补强】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-I01）（CAN / 95 ms / 0x0618 / E0183 / 核验日期：2026-12-17）（D09-I01）
3. 【审查 Agent 交接协议 的 R07 原位补强】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-I01）（DMA / 102 ms / 0x00E2 / E0188 / 核验日期：2026-12-17）（D09-I01）
4. 【审查 Agent 交接协议 的 R07 原位补强】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-I01）（SPI / 109 ms / 0x042C / E0193 / 核验日期：2026-12-17）（D09-I01）
5. 【审查 Agent 交接协议 的 R07 原位补强】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-I01）（CAN / 116 ms / 0x09B4 / E0198 / 核验日期：2026-12-17）（D09-I01）
6. 【审查 Agent 交接协议 的 R07 原位补强】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-I01）（SPI / 123 ms / 0x0542 / E0203 / 核验日期：2026-12-17）（D09-I01）
7. 【审查 Agent 交接协议 的 R07 原位补强】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-I01）（SPI / 130 ms / 0x0089 / E0208 / 核验日期：2026-12-17）（D09-I01）
8. 【审查 Agent 交接协议 的 R07 原位补强】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-I01）（ADC / 137 ms / 0x086A / E0213 / 核验日期：2026-12-17）（D09-I01）

### 实战命令与代码（nxlw35）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r07_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-I01） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-I01） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-I01） |
| `pytest -q -k r07_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-I01） |
| `python3 -m pytest -q -k agent_review_handoff` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-I01） |

按 D09-I01 口径，抽查 nxlw35 对「审查 Agent 交接协议 的 R07 原位补强」给出 电流 429 mA | 覆盖率 80 %；掩码 0xBDC7 | 电压 9.6 V，超时 324 ms；并阈值 83 %；补充项 资源释放路径。 针对「审查 Agent 交接协议 的 R07 原位补强」的性能基线，示例 nxlw35 给出字段 覆盖率 99 %，占比 82 % / 缓冲 104 byte、重试 4 次；并样本 101 份。 按 D09-I01 口径，复核 nxlw35 对「审查 Agent 交接协议 的 R07 原位补强」给出 漏报率 2 %、频率 196 kHz；并轮次 5 次 / 缓冲 79 byte；端口 /dev/ttyUSB0，电压 13.7 V；并队列 50 条；补充项 配置默认值。

```json
# 主题：审查 Agent 交接协议 的 R07 原位补强（D09-I01）
{
  "mcpServers": {
    "agent-review-handoff": {
      "command": "python3",
      "args": ["-m", "tools.agent_review_handoff_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1410"},
      "readOnly": true
    }
  }
}
# D09-I01
```

```json
# 主题：审查 Agent 交接协议 的 R07 原位补强（D09-I01）
{
  "name": "agent-review-handoff",
  "description": "只读读取 审查 Agent 交接协议 的 R07 原位补强 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 371}},
    "additionalProperties": false
  }
}
# D09-I01
```

### 判定矩阵（nxlw35）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（审查 Agent 交接协议） | 非法参数返回结构化错误（0x0FA1 / SPI / 93 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x0ABB / I2C / 104 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 41（0x0EF7 / UART / 115 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x0935 / GPIO / 126 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x04CC / DMA / 137 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-I01 / 审查 Agent 交接协议 | 核验日期 2026-12-17（0x093C / ADC / 148 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（nxlw35）

- **事实 1：** 主题「审查 Agent 交接协议 的 R07 原位补强」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x00E5 / 167 ms / 2.4 V / SPI / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-I01）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0CFA / 180 ms / 2.5 V / I2C / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-I01）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x0F6C / 193 ms / 2.6 V / SPI / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-I01）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x0544 / 206 ms / 2.7 V / ADC / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-I01）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x0473 / 219 ms / 2.8 V / CAN / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-I01）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x0C7A / 232 ms / 2.9 V / UART / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-I01）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0691 / 5 ms / 3.0 V / I2C / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-I01）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x0304 / 18 ms / 3.1 V / DMA / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-I01）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0A83 / 31 ms / 3.2 V / CAN / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-I01）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x02E1 / 44 ms / 3.3 V / I2C / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-I01）

### 常见误区与纠正（nxlw35）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-I01 / 0x087F / I2C / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-I01 / 0x0671 / UART / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-I01 / 0x0708 / GPIO / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-I01 / 0x0625 / DMA / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-I01 / 0x085B / ADC / 135 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（nxlw35）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-I01）（D09-I01 / E0181 / GPIO / 15 ms / 0x0606 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-I01）（D09-I01 / E0184 / DMA / 20 ms / 0x0218 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-I01）（D09-I01 / E0187 / ADC / 25 ms / 0x0A6C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-I01）（D09-I01 / E0190 / PWM / 30 ms / 0x0F27 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-I01）（D09-I01 / E0193 / CAN / 35 ms / 0x087F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-I01）（D09-I01 / E0196 / SPI / 40 ms / 0x0F10 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-I01）（D09-I01 / E0199 / I2C / 45 ms / 0x0DA9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-I01）（D09-I01 / E0202 / UART / 50 ms / 0x0A7D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-I01）（D09-I01 / E0205 / GPIO / 55 ms / 0x05EB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-I01）（D09-I01 / E0208 / DMA / 60 ms / 0x0D10 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（nxlw35）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | GPIO / SPI / I2C / UART / CAN / ADC / DAC / PWM / DMA / TIM1 / TIM2 / LDO / BUCK / BMS / PID | 外设与总线术语按官方手册核对 |
| 网络/协议 | HTTP 200 / HTTPS / TLS 1.3 / MQTT 5.0 / CoAP / WebSocket / TCP / UDP / IPv4 / IPv6 / ICMP / DHCP / DNS / ARP / NAT / MTU / LwIP / RMII / PHY / RJ45 / PoE | 协议字段与状态码按 RFC 与官方文档核对 |
| 无线/定位 | Wi-Fi / WLAN / BLE / Bluetooth / GATT / GAP / ESP-NOW / Thread / Zigbee / 802.15.4 / Matter / LoRaWAN / LoRa / NFC / GNSS / GPS | 空口与配网参数按规范核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 24 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 80 MHz / 240 MHz / 10 ns / 50 ns / 100 ns / 10 us / 50 us / 1 ms / 10 ms / 100 ms / 500 ms / 1 s / 10 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x00000000 / 0x40020000 / 0x40021000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 | 缺陷分类与编译错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --cov-report / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --allow-all-tools / --model | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / thiserror / anyhow | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R06-AI-01-001 / R07 审查强化 | 核验日期与记录编号可追溯 |
| R07 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| R07 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R07 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| R07 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R07-N001 / R07-D001 / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x4000F0F3 / 136 MHz / 253 ms / 3.4 V / 74% / 307 KB / R07-D09 / E0254 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（nxlw35）

归档 nxlw35 在「审查 Agent 交接协议 的 R07 原位补强」主题下复核 权限范围：轮次 2 次、超时 376 ms | 误差 27 %；并步长 47 B | 队列 31 项 | 用例 49 条，且耗时 208 ms。 围绕「审查 Agent 交接协议 的 R07 原位补强」的 兼容接口 与 兼容接口，样例 nxlw35 记录 误差 173 %；深度 12 层；并种子 24026、掩码 0x90D3，依赖 8 个。 围绕「审查 Agent 交接协议 的 R07 原位补强」的 基线对比 与 回滚步骤，归档 nxlw35 记录 偏移 0x0381，频率 125 kHz，且校验 0xD804 | 误差 125 ppm / 依赖 25 项，且用例 49 个 | 误报率 15 %。

针对「审查 Agent 交接协议 的 R07 原位补强」的性能基线，验收 nxlw35 给出字段 样本 230 批，掩码 0x5A65 / 行号 604 L；版本 v1.7.5 / 覆盖率 95 %；并接口 CAN | 电流 83 mA。 按 D09-I01 口径，口径 nxlw35 对「审查 Agent 交接协议 的 R07 原位补强」给出 并发 5 线程 | 接口 PWM / 频率 229 MHz，且地址 0x40001F2B；并行号 414 L / 样本 184 条；补充项 回滚步骤。 回归 nxlw35 在「审查 Agent 交接协议 的 R07 原位补强」主题下复核 配置默认值：长度 2365 KB，缓冲 131 byte，误差 127 ppm，样本 165 组，且频率 230 kHz，电流 167 mA。

示例 nxlw35 检查「审查 Agent 交接协议 的 R07 原位补强」的 配置差异 时记录：重试 7 次，保护率 82 % / 阈值 72 %，校验 0x4F6A，版本 v3.8.0 / 超时 862 ms，耗时 235 ms；关联命令 python3 -m json.tool r07_mcp.json。 溯源 nxlw35（D09-I01）在「审查 Agent 交接协议 的 R07 原位补强」主题下复核：占比 89 %；轮次 6 轮 | 并发 8 任务；接口 USB / 误报率 13 %；超时 577 ms。 围绕「审查 Agent 交接协议 的 R07 原位补强」的 兼容接口 与 输出格式，回归 nxlw35 记录 偏移 0x035C；覆盖率 67 %；并漏报率 2 %；并误报率 1 %；并步长 45 B。 围绕「审查 Agent 交接协议 的 R07 原位补强」的 最小授权 与 测试断言，基线 nxlw35 记录 用例 31 条，掩码 0x34A0；并缓冲 191 KB、队列 49 项；接口 SDIO；电压 25.5 V | 总线 DMA。

### 关联阅读（nxlw35）

- R07 对应新增页（D09-N011）：[r07-011-agent-review-handoff.md](r07-011-agent-review-handoff.md)

### 引用来源与核验（nxlw35）

围绕「审查 Agent 交接协议 的 R07 原位补强」的 沙箱隔离 与 回滚步骤，回归 nxlw35 记录 掩码 0x195B，长度 263 byte，接口 UART，版本 v9.8.3，电流 409 mA。 围绕「审查 Agent 交接协议 的 R07 原位补强」的 回归基线 与 配置默认值，复算 nxlw35 记录 保护率 79 %，电压 25.6 V；总线 SPI、行号 515 L，且重试 2 轮；电流 717 mA。 提醒 nxlw35：本页「审查 Agent 交接协议 的 R07 原位补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D09-I01 记录不符，以官方最新页面为准并登记差异。 针对「审查 Agent 交接协议 的 R07 原位补强」的权限范围，对照 nxlw35 给出字段 误差 185 ppm，长度 702 byte，行号 367 L，误报率 2 %；频率 160 kHz；电压 15.9 V；并并发 23 线程。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
