---
title: "深化：权限审批与网络沙箱手册：OpenAI Codex CLI × CoAP 与 Thread/Matter 入网——自动化脚本与批处理"
description: "自动化脚本与批处理：围绕「权限审批与网络沙箱手册：OpenAI Codex CLI × CoAP 与 Thread/Matter 入网」补充 CoAP 与 Thread/Matter 入网失败回退、跨工具同任务差异与团队策略审计（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "coap-thread", "topic/coap", "topic/thread"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r05-002-tool-02-permission-sandbox.md"
fact_card: true
sources:
  - "Codex CLI 文档 · https://developers.openai.com/codex/cli/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 定价 · https://openai.com/api/pricing/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 7252 CoAP · https://www.rfc-editor.org/rfc/rfc7252.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF OpenThread 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与网络沙箱手册：OpenAI Codex CLI × CoAP 与 Thread/Matter 入网——自动化脚本与批处理

「深化：权限审批与网络沙箱手册：OpenAI Codex CLI × CoAP 与 Thread/Matter 入网——自动化脚本与批处理」不假设读者已记住手册细节，因此把对象「OpenAI Codex CLI（CoAP 与 Thread/Matter 入网场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-deepen-002）。本页按自动化脚本与批处理组织：验收命令为 `codex --version`，通过标准为「核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 4243 示例：帧长 51 B、CRC16=0xF0A3、RSSI -48 dBm、退避 8 s、输入约 363 token/输出约 523 token（示例单价折算 USD 0.000736）。

## 事实与参数锚点：深化：权限审批与网络沙箱手册…（D04-deepen-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenAI Codex CLI（CoAP 与 Thread/Matter 入网场景） · 记录 D04-deepen-002 |
| 主题焦点 | 自动化脚本与批处理：围绕「权限审批与网络沙箱手册：OpenAI Codex CLI × CoAP 与 Thread/Matter 入网」补充 CoAP 与 Thread/Matter 入网失败回退… · 记录 D04-deepen-002 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D04-deepen-002 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D04-deepen-002 |
| 主验证命令 | `codex --version` · 记录 D04-deepen-002 |
| 验收指标 | 核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-deepen-002 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D04-deepen-002 |

## 现场速查卡：深化：权限审批与网络沙箱手册：OpenAI…（D04-deepen-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D04-deepen-002） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4243 示例：帧长 51 B、CRC16=0xF0A3、RSSI -48 dBm、退避 8 s、输入约 363 token/输出约 523 token（示例单价折算 USD 0.000736） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-deepen-002 的版本、链接与复查周期 |

## 本页事实清单（D04-deepen-002）

- **事实 1：** 工具身份：OpenAI Codex CLI 属于终端编码代理，厂商 OpenAI，适用版本 2026-12 当前稳定 CLI（D04-deepen-002）
- **事实 2：** 计费事实：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位），也可用 OpenAI API key 按每百万…（D04-deepen-002）
- **事实 3：** 许可事实：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发；模型为专有 API。（D04-deepen-002）
- **事实 4：** 数据条款：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项。（D04-deepen-002）
- **事实 5：** 上下文限制：上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status 查看 token 用量与当前配置。（D04-deepen-002）
- **事实 6：** 平台与模型：macOS、Linux、Windows；支持订阅登录或 OPENAI_API_KEY；可在 IDE 扩展与云端 Codex 之间切换。（D04-deepen-002）
- **事实 7：** 命令示例：`codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；/model 切换模型；/status 查看上下文。`（D04-deepen-002）
- **事实 8：** 权限与沙箱：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots 限制写路径…（D04-deepen-002）
- **事实 9：** 补充能力与网络调试映射：配置位于 ~/.codex/config.toml；sandbox_mode 可选 read-only/workspace-write/danger-full-access；支持…；本页角度自动化脚本与批处理，场景 CoAP 与 Thread/Matter 入网（D04-deepen-002）
- **事实 10：** 官方来源：Codex CLI 文档 https://developers.openai.com/codex/cli/；核验日期 2026-12-16（D04-deepen-002）

## 工程场景与边界条件：深化：权限审批与网络沙箱手册…（D04-deepen-002）

「深化：权限审批与网络沙箱手册：OpenAI Codex CLI × CoAP 与 Thread…」（D04-deepen-002）不假设读者记住手册细节，先把 OpenAI Codex CLI（CoAP 与 Thread/Matter 入网场景） 的寄存器/协议字段与自动化脚本与批处理的观测点放到同一证据目录。（记录 S4243-1794/1） 把正常与异常现象都转为可判定条目，并保存到 CoAP 与 Thread/Matter 入网的证据目录；参数 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…。（记录 S4243-1794/2）

把以下内容写入 D04-deepen-002 的复现记录：抓包/日志输出脱敏且不含 token 或密码（S4243-1794）。复核清单第 D04-deepen-002 项：按最小权限配置规则/沙箱并测试越界（编号 S4243-1794）。对 D04-deepen-002 的验收而言，工具身份：OpenAI Codex CLI 属于终端编码代理，厂商 OpenAI，适用版本 2026-12 当前稳定 CLI（D04-deepen-002）；核对通过后登记 S4243-1794。

从 CoAP 与 Thread/Matter 入网的观测点出发，计费事实：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位），也可用 OpenAI API key 按每百万…（D04-deepen-002）；D04-deepen-002 的复跑结果记入 S4243-1794。结合 CoAP 与 Thread/Matter 入网的现场条件，数据条款：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项（补充：见「深化：权限审批与网络沙箱手册：OpenAI Codex CLI × CoAP 与 Thread/Matter 入网——自动化脚本与批处理」）。（D04-deepen-002）；在 D04-deepen-002 中以 `codex --version` 复验并登记 S4243-1794。记录 D04-deepen-002/S4243-1794 的示例参数：51 B 帧、0xF0A3 校验、-48 dBm、8 s 退避、363/523 token（USD 0.000736）。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「深化：权限审批与网络沙箱手册：OpenAI Codex CLI × CoAP 与 Thread/Matter 入网——自动化脚本与批处理」）。（记录 S4243-1794/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 CoAP 与 Thread/Matter 入网故障先读本页清单避免重复踩坑。（记录 S4243-1794/4）

将平台与模型：macOS、Linux、Windows；支持订阅登录或 OPENAI_API_KEY；可在 IDE 扩展与云端 Codex 之间切换。（D04-deepen-002） 列为 D04-deepen-002 的必填证据（编号 S4243-1794）。在 CoAP 与 Thread/Matter 入网任务里，权限与沙箱：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots 限制写路径…（D04-deepen-002），随后用 D04-deepen-002/S4243-1794 的记录对照预期。将官方来源：Codex CLI 文档 https://developers.openai.com/codex/cli/；核验日期 2026-12-16（D04-deepen-002） 列为 D04-deepen-002 的必填证据（编号 S4243-1794）。本页 S4243-1794 复算样例：0xF0A3（CRC16）、51 B 载荷、-48 dBm、8 s、363/523 token、USD 0.000736，记录于 D04-deepen-002。

面向 CoAP 与 Thread/Matter 入网的「深化：权限审批与网络沙箱手册：OpenAI Codex CLI × CoAP 与 Thread…」（D04-deepen-002）：先列自动化脚本与批处理的输入/输出与判定阈值，再运行 `codex --version` 对照结果。（记录 S4243-1794/5） 对 D04-deepen-002 的预算口径（S4243-1794）：输入 363 token、输出 523 token、折算 USD 0.000736；伴随 0xF0A3/51 B/-48 dBm/8 s 的复算参数。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「深化：权限审批与网络沙箱手册：OpenAI Codex CLI × CoAP 与 Thread/Matter 入网——自动化脚本与批处理」）。（记录 S4243-1794/6）

记录 D04-deepen-002 的关键前提：CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11、Content-Format=12、Uri-Query=15、Block2=23、Block1=27；802.15.4 信道 11–26；对应 S4243-1794 的证据文件。面向 CoAP 与 Thread/Matter 入网的交叉验证：OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端，与 S4243-1794 对应的日志/抓包时间窗一并归档（D04-deepen-002）。现场核对项（D04-deepen-002）：典型故障现象：CoAP 4.04 或超时无响应，同时保留 S4243-1794 的原始输出。

## 方法要点（8 条）（D04-deepen-002）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `codex --version` 的退出码/摘要，再决定是否修改配置或代码。记录 D04-deepen-002：对象 OpenAI Codex CLI（CoAP 与 Thread/Matter 入网场景），方法自动化脚本与批处理，验收命令 `codex --version`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Codex CLI 文档，噪声日志先裁剪并保留行号。本页输入标识 tool-02-permission-sandbox-automation，来源锚点 Codex CLI 文档，算例/预算种子 4243 示例：帧长 51 B、CRC16=0xF0A3、RSSI -48 dBm、退避 8 s、输入约 363 token/输出约 523 token（示例单价折算 USD 0.000736）。
3. **事实参数与口径。** 参数与寄存器以 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项… 为准，写清单位、位宽与条件（如 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…）；涉及写 1 清除/只读位需回读确认。核验口径 D04-deepen-002：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D04-deepen-002：先执行 `codex --version` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D04-deepen-002）：核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D04-deepen-002）：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱…；次级风险登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API…。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 4243 示例：帧长 51 B、CRC16=0xF0A3、RSSI -48 dBm、退避 8 s、输入约 363 token/输出约 523 token（示例单价折算 USD 0.000736） 记录。边界记录（D04-deepen-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `codex --version` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D04-deepen-002）：下次重跑 `codex --version`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D04-deepen-002）

以下命令按 CoAP 与 Thread/Matter 入网与自动化脚本与批处理的路径改写后执行，输出与版本需保存到证据目录（记录 D04-deepen-002）（补充：见「深化：权限审批与网络沙箱手册：OpenAI Codex CLI × CoAP 与 Thread/Matter 入网——自动化脚本与批处理」）。

```bash
codex --version
codex "修复失败测试"
codex --ask-for-approval on-request
ot-ctl state
ot-ctl dataset active -x
ot-ctl ifconfig up && ot-ctl thread start
# 证据保存与校验：种子 4243 示例：帧长 51 B、CRC16=0xF0A3、RSSI -48 dBm、退避 8 s、输入约 363 token/输出约 523 token（示例单价折算 USD 0.000736）
sha256sum evidence_D04-deepen-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-deepen-002）

```json
{
  "tool": "OpenAI Codex CLI",
  "version": "2026-12 当前稳定 CLI",
  "aspect": "权限审批与网络沙箱",
  "price_reviewed_at": "2026-12-16",
  "permission": "approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与…",
  "data_terms": "登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项。",
  "limit": "上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status 查看 token 用量与当前配置。"
}
```

## 记录与判定表（D04-deepen-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：权限审批与网络沙箱手册：OpenAI…」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「深化：权限审批与网络沙箱手册：OpenAI…」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「深化：权限审批与网络沙箱手册：OpenAI…」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「深化：权限审批与网络沙箱手册：OpenAI…」核对：核验 OpenAI Codex CLI 官方价格/版本/许可… | 是否满足「核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款… | 命令 `codex --version` 输出/日志 | 通过 / 需复核（D04-deepen-002） |
| 检查维度 5 | 「深化：权限审批与网络沙箱手册：OpenAI…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `codex --version` 输出/日志 | 通过 / 需复核（D04-deepen-002） |

## 预算与权限边界表（D04-deepen-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 363 token / 输出约 523 token | 按示例单价折算 USD 0.000736；种子 4243 示例：帧长 51 B、CRC16=0xF0A3、RSSI -48 dBm、退避 8 s、输入约 363 token/输出约 523 token（示例单价折算 USD 0.000736） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -48 dBm，帧长 51 B，CRC16=0xF0A3 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-deepen-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D04-deepen-002）

- **误区 1：** 把「approval 模式含 suggest/auto-edit/full-auto 语义…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-deepen-002）。纠正：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束…（记录 D04-deepen-002）。
- **误区 2：** 未核对版本与来源就引用参数：Codex CLI 文档的适用版本/章节需与 CoAP 与 Thread/Matter 入网匹配（D04-deepen-002）。纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D04-deepen-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖登录 ChatGPT 账户时按 OpenAI 数据条款；API…，必须保留失败输出与 diff（D04-deepen-002）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-deepen-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4243 示例：帧长 51 B、CRC16=0xF0A3、RSSI -48 dBm、退避 8 s、输入约 363 token/输出约 523 token（示例单价折算 USD 0.000736） 仅作口径说明，上板需仪器与环境记录（D04-deepen-002）。纠正：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置…（记录 D04-deepen-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-deepen-002）。纠正：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束…（记录 D04-deepen-002）。

## 核对清单（D04-deepen-002）

- [ ] 核验 OpenAI Codex CLI 官方价格/版本/许可/数据条款（2026-12-16）（D04-deepen-002）
- [ ] 规则文件/配置与当前版本字段一致（D04-deepen-002）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-deepen-002）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-deepen-002）
- [ ] 命令可复制复跑并记录退出码（D04-deepen-002）
- [ ] 团队席位/预算/退出迁移有记录（D04-deepen-002）
- [ ] 已保存 `codex --version` 的原始输出、退出码与版本/日期（2026-12-16）（D04-deepen-002）
- [ ] 已核对 Codex CLI 文档的适用版本/章节并标注来源（D04-deepen-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-deepen-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-deepen-002）

## 关联页面（D04-deepen-002）

- 基础页：[r05-002-tool-02-permission-sandbox.md](r05-002-tool-02-permission-sandbox.md)
- 同模块关联：[r05-deepen-018-tool-18-noninteractive-multifile-mcp-perm.md](r05-deepen-018-tool-18-noninteractive-multifile-mcp-perm.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

## 引用来源与核验（D04-deepen-002）

以下来源用于「深化：权限审批与网络沙箱手册：OpenAI Codex CLI…」 口径核对（记录 D04-deepen-002），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-002）
- OpenAI 定价：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-002）
- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-002）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-002）

---

**上一篇**：[Claude Code 配置与规则文件：BLE GATT/GAP 连接与通知项目落地——弱](./r05-deepen-001-tool-01-config-rule-weaknet-stress.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[OpenAI Codex Cloud 配置实录：非交互批量与多文件补丁（LwIP/TCP）](./r05-deepen-003-tool-03-noninteractive-multifile-handoff.md)
