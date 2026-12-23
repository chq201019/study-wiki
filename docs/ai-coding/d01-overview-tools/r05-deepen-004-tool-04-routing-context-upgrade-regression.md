---
title: "深化：Gemini CLI 选型速查：模型路由、上下文窗口与长日志与协议调试工作流——版本升级回归"
description: "版本升级回归：围绕 Gemini CLI 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务 CoAP 与 Thread/Matter 入网调试（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "coap-thread", "topic/coap", "topic/thread"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r05-004-tool-04-routing-context.md"
fact_card: true
sources:
  - "Gemini CLI 文档 · https://google-gemini.github.io/gemini-cli/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gemini API 定价 · https://ai.google.dev/gemini-api/docs/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 7252 CoAP · https://www.rfc-editor.org/rfc/rfc7252.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF OpenThread 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Gemini CLI 选型速查：模型路由、上下文窗口与长日志与协议调试工作流——版本升级回归

「深化：Gemini CLI 选型速查：模型路由、上下文窗口与长日志与协议调试工作流——版本升级回归」不假设读者已记住手册细节，因此把对象「Gemini CLI（CoAP 与 Thread/Matter 入网场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-deepen-004）。本页按版本升级回归组织：验收命令为 `gemini --version`，通过标准为「核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 1410 示例：帧长 98 B、CRC16=0x40E2、RSSI -75 dBm、退避 1 s、输入约 330 token/输出约 570 token（示例单价折算 USD 0.000783）。

## 本页信息卡：深化：Gemini CLI 选型速查…（D01-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Gemini CLI（CoAP 与 Thread/Matter 入网场景） · 记录 D01-deepen-004 |
| 主题焦点 | 版本升级回归：围绕 Gemini CLI 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务 CoAP 与 Thread/Matter 入网调试 · 记录 D01-deepen-004 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D01-deepen-004 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D01-deepen-004 |
| 主验证命令 | `gemini --version` · 记录 D01-deepen-004 |
| 验收指标 | 核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-deepen-004 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D01-deepen-004 |

## 协议字段与现象速查：深化：Gemini CLI 选型速查…（D01-deepen-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D01-deepen-004） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1410 示例：帧长 98 B、CRC16=0x40E2、RSSI -75 dBm、退避 1 s、输入约 330 token/输出约 570 token（示例单价折算 USD 0.000783） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-deepen-004 的版本、链接与复查周期 |

## 具体事实（10 项）（D01-deepen-004）

- **事实 1：** 工具身份：Gemini CLI 属于终端编码代理，厂商 Google，适用版本 2026-12 当前稳定版（D01-deepen-004）
- **事实 2：** 计费事实：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini API key 按每百万 token 计费或…（D01-deepen-004）
- **事实 3：** 许可事实：Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini 模型为专有服务。（D01-deepen-004）
- **事实 4：** 数据条款：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认，不要把密钥提交到仓库。（D01-deepen-004）
- **事实 5：** 上下文限制：上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token 计费；长会话可用 /compress。（D01-deepen-004）
- **事实 6：** 平台与模型：macOS、Linux、Windows（Node.js 环境）；支持 Google 登录、GEMINI_API_KEY、Vertex AI；可在 VS Code 侧栏使用。（D01-deepen-004）
- **事实 7：** 命令示例：`gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；/memory show；/compress。`（D01-deepen-004）
- **事实 8：** 权限与沙箱：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS Seatbelt）与 GEMINI.md 规则。（D01-deepen-004）
- **事实 9：** 补充能力与网络调试映射：支持 MCP 服务器、GEMINI.md 分层上下文、内置 Google Search 与文件读取工具；--sandbox 指定隔离运行。；本页角度版本升级回归，场景 CoAP 与 Thread/Matter 入网（D01-deepen-004）
- **事实 10：** 官方来源：Gemini CLI 文档 https://google-gemini.github.io/gemini-cli/；核验日期 2026-12-16（D01-deepen-004）

## 场景拆解与工程边界：深化：Gemini CLI 选型速查…（D01-deepen-004）

「深化：Gemini CLI 选型速查：模型路由、上下文窗口与长日志与协议调试工作流——版本升级回归」（D01-deepen-004）不假设读者记住手册细节，先把 Gemini CLI（CoAP 与 Thread/Matter 入网场景） 的寄存器/协议字段与版本升级回归的观测点放到同一证据目录。（记录 S1410-9041/1） 把正常与异常现象都转为可判定条目，并保存到 CoAP 与 Thread/Matter 入网的证据目录；参数 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…。（记录 S1410-9041/2）

具体到 D01-deepen-004：典型故障现象：CoAP 4.04 或超时无响应。将日志样例：I (2330) openthread: State: detached -> child 列为 D01-deepen-004 的必填证据（编号 S1410-9041）。具体到 D01-deepen-004：日志样例：W (8000) coap: retransmission #4 timeout。

针对版本升级回归的落地：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器…；把 D01-deepen-004 的判定结果写入 S1410-9041。在执行记录中补充：Thread 数据集（信道/PAN ID/网络密钥）不一致，并由 D01-deepen-004 的验收清单核对（S1410-9041）。示例值核对行（D01-deepen-004 / S1410-9041）：98 B、CRC16=0x40E2、-75 dBm、退避 1 s、token 330/570、费用 USD 0.000783。

若日志或抓包与预期不符，先复核 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项… 与版本信息，再调整假设（D01-deepen-004）（补充：见「深化：Gemini CLI 选型速查：模型路由、上下文窗口与长日志与协议调试工作流——版本升级回归」）。（记录 S1410-9041/3） 记录 D01-deepen-004 的下一步：按 `gemini --version` 复跑并保存输出；若仍失败，把 approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式… 写成最小反例。（记录 S1410-9041/4）

围绕 D01-deepen-004，核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16）；该条对应记录编号 S1410-9041。另一条可核验信息：只读/写操作权限分级并测试拒绝越界；它决定 CoAP 与 Thread/Matter 入网的排错顺序与回退点（D01-deepen-004 / S1410-9041）（补充：见「深化：Gemini CLI 选型速查：模型路由、上下文窗口与长日志与协议调试工作流——版本升级回归」）。围绕 D01-deepen-004，核对官方文档、版本与价格/许可字段；该条对应记录编号 S1410-9041。本页 D01-deepen-004 的种子算例（S1410-9041）：帧长 98 B、CRC16=0x40E2、RSSI -75 dBm、退避 1 s、输入约 330 token/输出约 570 token（USD 0.000783）。

对「深化：Gemini CLI 选型速查：模型路由、上下文窗口与长日志与协议调试工作流——版本升级回归」而言（D01-deepen-004），最省时间的顺序是先核对 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…，再按版本升级回归执行并保留 `gemini --version` 的原始输出。（记录 S1410-9041/5） 对 D01-deepen-004 的预算口径（S1410-9041）：输入 330 token、输出 570 token、折算 USD 0.000783；伴随 0x40E2/98 B/-75 dBm/1 s 的复算参数。本页算例/预算口径：种子 1410 示例：帧长 98 B、CRC16=0x40E2、RSSI -75 dBm、退避 1 s、输入约 330 token/输出约 570 token（示例单价折算 USD 0.000783）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S1410-9041/6）

围绕 D01-deepen-004，用网络调试任务验证命令与输出；该条对应记录编号 S1410-9041。面向 CoAP 与 Thread/Matter 入网，计费事实：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini API key 按每百万 token 计费或…（D01-deepen-004）；若偏差超阈值，按 D01-deepen-004 的步骤回退（S1410-9041）。对 D01-deepen-004 而言，数据条款：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认，不要把密钥提交到仓库。（D01-deepen-004），这是后续判定与回归的依据（S1410-9041）。

## 关键结论与口径（8 条）（D01-deepen-004）

1. **范围与完成定义。** 「深化：Gemini CLI 选型速查：模型路由、上下文窗口与长日志与协议调试工作流——版本升级回归」的第一约束是边界：对象 Gemini CLI（CoAP 与 Thread/Matter 入网场景），方法版本升级回归，禁止把示例值当实测，任何范围外优化另立任务。记录 D01-deepen-004：对象 Gemini CLI（CoAP 与 Thread/Matter 入网场景），方法版本升级回归，验收命令 `gemini --version`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Gemini CLI 文档，噪声日志先裁剪并保留行号。本页输入标识 tool-04-routing-context-upgrade-regression，来源锚点 Gemini CLI 文档，算例/预算种子 1410 示例：帧长 98 B、CRC16=0x40E2、RSSI -75 dBm、退避 1 s、输入约 330 token/输出约 570 token（示例单价折算 USD 0.000783）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 1410 示例：帧长 98 B、CRC16=0x40E2、RSSI -75 dBm、退避 1 s、输入约 330 token/输出约 570 token（示例单价折算 USD 0.000783） 仅用于说明计算口径。核验口径 D01-deepen-004：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D01-deepen-004：先执行 `gemini --version` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D01-deepen-004）：核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D01-deepen-004）：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式…；次级风险免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google…。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D01-deepen-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D01-deepen-004）：下次重跑 `gemini --version`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D01-deepen-004）

以下命令按 CoAP 与 Thread/Matter 入网与版本升级回归的路径改写后执行，输出与版本需保存到证据目录（记录 D01-deepen-004）（补充：见「深化：Gemini CLI 选型速查：模型路由、上下文窗口与长日志与协议调试工作流——版本升级回归」）。

```bash
gemini --version
gemini -p "解释构建失败"
gemini --approval-mode plan
ot-ctl state
ot-ctl dataset active -x
ot-ctl ifconfig up && ot-ctl thread start
# 证据保存与校验：种子 1410 示例：帧长 98 B、CRC16=0x40E2、RSSI -75 dBm、退避 1 s、输入约 330 token/输出约 570 token（示例单价折算 USD 0.000783）
sha256sum evidence_D01-deepen-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-deepen-004）

```json
{
  "tool": "Gemini CLI",
  "version": "2026-12 当前稳定版",
  "aspect": "版本升级回归",
  "price_reviewed_at": "2026-12-16",
  "permission": "approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS Seatbelt…",
  "data_terms": "免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认…",
  "limit": "上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token 计费；长会话可用 /compress。"
}
```

## 判定矩阵与证据（D01-deepen-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Gemini CLI 选型速查：模型路由…」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「深化：Gemini CLI 选型速查：模型路由…」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「深化：Gemini CLI 选型速查：模型路由…」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「深化：Gemini CLI 选型速查：模型路由…」核对：核验 Gemini CLI 官方价格/版本/许可/数据条款… | 是否满足「核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `gemini --version` 输出/日志 | 通过 / 需复核（D01-deepen-004） |
| 检查维度 5 | 「深化：Gemini CLI 选型速查：模型路由…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `gemini --version` 输出/日志 | 通过 / 需复核（D01-deepen-004） |

## 预算与权限边界表（D01-deepen-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 330 token / 输出约 570 token | 按示例单价折算 USD 0.000783；种子 1410 示例：帧长 98 B、CRC16=0x40E2、RSSI -75 dBm、退避 1 s、输入约 330 token/输出约 570 token（示例单价折算 USD 0.000783） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -75 dBm，帧长 98 B，CRC16=0x40E2 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-deepen-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D01-deepen-004）

- **误区 1：** 把「approval-mode 含 default/auto_edit/yolo/plan，默认询问…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-deepen-004）。纠正：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud…（记录 D01-deepen-004）。
- **误区 2：** 未核对版本与来源就引用参数：Gemini CLI 文档的适用版本/章节需与 CoAP 与 Thread/Matter 入网匹配（D01-deepen-004）。纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D01-deepen-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费…，必须保留失败输出与 diff（D01-deepen-004）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-deepen-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1410 示例：帧长 98 B、CRC16=0x40E2、RSSI -75 dBm、退避 1 s、输入约 330 token/输出约 570 token（示例单价折算 USD 0.000783） 仅作口径说明，上板需仪器与环境记录（D01-deepen-004）。纠正：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器…（记录 D01-deepen-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-deepen-004）。纠正：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud…（记录 D01-deepen-004）。

## 核对清单（D01-deepen-004）

- [ ] 核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16）（D01-deepen-004）
- [ ] 规则文件/配置与当前版本字段一致（D01-deepen-004）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-deepen-004）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-deepen-004）
- [ ] 命令可复制复跑并记录退出码（D01-deepen-004）
- [ ] 团队席位/预算/退出迁移有记录（D01-deepen-004）
- [ ] 已保存 `gemini --version` 的原始输出、退出码与版本/日期（2026-12-16）（D01-deepen-004）
- [ ] 已核对 Gemini CLI 文档的适用版本/章节并标注来源（D01-deepen-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-deepen-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-deepen-004）

## 参考与互链（D01-deepen-004）

- 基础页：[r05-004-tool-04-routing-context.md](r05-004-tool-04-routing-context.md)
- 同模块关联：[r05-deepen-001-tool-01-egress-offline-routing-context.md](r05-deepen-001-tool-01-egress-offline-routing-context.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 引用来源与核验（D01-deepen-004）

以下来源用于「深化：Gemini CLI 选型速查：模型路由…」 口径核对（记录 D01-deepen-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Gemini CLI 文档：[https://google-gemini.github.io/gemini-cli/](https://google-gemini.github.io/gemini-cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-004）
- Gemini API 定价：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-004）
- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-004）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-004）

---

**上一篇**：[面向联网固件团队的 OpenAI Codex Cloud MCP 工具权限与数据外发核对](./r05-deepen-003-tool-03-mcp-perm-audit-license.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[GitHub Copilot 在 Wi-Fi/BLE/MQTT 项目中的团队席位、成本与](./r05-deepen-005-tool-05-team-seat-cross-tool.md)
