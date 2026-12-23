---
title: "Qwen Code 模型路由、上下文窗口与长日志评估：从官方来源到无线项目验收"
description: "核验 Qwen Code 在模型路由、上下文窗口与长日志上的事实与边界，并映射到 CoAP 与 Thread/Matter 入网调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "coap-thread", "topic/coap", "topic/thread"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Qwen Code 文档 · https://qwenlm.github.io/qwen-code-docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Qwen Code 仓库 · https://github.com/QwenLM/qwen-code · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 7252 CoAP · https://www.rfc-editor.org/rfc/rfc7252.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF OpenThread 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Qwen Code 模型路由、上下文窗口与长日志评估：从官方来源到无线项目验收

「Qwen Code 模型路由、上下文窗口与长日志评估：从官方来源到无线项目验收」不假设读者已记住手册细节，因此把对象「Qwen Code（CoAP 与 Thread/Matter 入网场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-new-016）。本页按模型路由、上下文窗口与长日志组织：验收命令为 `qwen --version`，通过标准为「核验 Qwen Code 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 2561 示例：帧长 49 B、CRC16=0x63B1、RSSI -71 dBm、退避 2 s、输入约 1481 token/输出约 281 token（示例单价折算 USD 0.000781）。

## 场景事实卡：Qwen Code 模型路由…（D01-new-016）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Qwen Code（CoAP 与 Thread/Matter 入网场景） · 记录 D01-new-016 |
| 主题焦点 | 核验 Qwen Code 在模型路由、上下文窗口与长日志上的事实与边界，并映射到 CoAP 与 Thread/Matter 入网调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期… · 记录 D01-new-016 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D01-new-016 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D01-new-016 |
| 主验证命令 | `qwen --version` · 记录 D01-new-016 |
| 验收指标 | 核验 Qwen Code 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-new-016 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D01-new-016 |

## 协议参数与错误码速查：Qwen Code 模型路由…（D01-new-016）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D01-new-016） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2561 示例：帧长 49 B、CRC16=0x63B1、RSSI -71 dBm、退避 2 s、输入约 1481 token/输出约 281 token（示例单价折算 USD 0.000781） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-new-016 的版本、链接与复查周期 |

## 本页事实清单（D01-new-016）

- **事实 1：** 工具身份：Qwen Code 属于终端编码代理，厂商 Alibaba / Qwen，适用版本 2026-12 当前版本（D01-new-016）
- **事实 2：** 计费事实：CLI 开源免费（Apache-2.0）；使用 Qwen 模型可经 DashScope/阿里云百炼按 token 计费，也可配置 OpenAI 兼容端点或本地模型；免费额度以官网为准。（D01-new-016）
- **事实 3：** 许可事实：Apache-2.0 开源（QwenLM/qwen-code 仓库为准）；Qwen 模型有开源权重与商业 API 两种形态。（D01-new-016）
- **事实 4：** 数据条款：请求发往所选端点；DashScope 与自部署模型的数据条款不同，企业应选择合规区域与零留存配置。（D01-new-016）
- **事实 5：** 上下文限制：支持大上下文 Qwen 模型（窗口按具体模型卡）；终端会话与文件读取受模型窗口限制，可配置压缩。（D01-new-016）
- **事实 6：** 平台与模型：macOS、Linux、Windows（Node.js）；支持 Qwen3-Coder 等模型、OpenAI 兼容端点与本地部署。（D01-new-016）
- **事实 7：** 命令示例：`qwen --version；qwen -p "生成单元测试"；/auth 配置认证；/model 切换模型；配置文件位于 ~/.qwen/。`（D01-new-016）
- **事实 8：** 权限与沙箱：默认询问工具执行与文件修改；支持 approval 模式与沙箱配置；项目规则可由 QWEN.md 提供。（D01-new-016）
- **事实 9：** 补充能力与网络调试映射：支持 OpenAI 兼容 API、MCP、子代理/工具调用与 QWEN.md 项目上下文；适合在已有 Qwen 生态中复用密钥与配额。；本页角度模型路由、上下文窗口与长日志，场景 CoAP 与 Thread/Matter 入网（D01-new-016）
- **事实 10：** 官方来源：Qwen Code 文档 https://qwenlm.github.io/qwen-code-docs/；核验日期 2026-12-16（D01-new-016）

## 场景说明与限制条件：Qwen Code 模型路由…（D01-new-016）

阅读「Qwen Code 模型路由、上下文窗口与长日志评估：从官方来源到无线项目验收」（D01-new-016）前先确认 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…，再按模型路由、上下文窗口与长日志收集证据并运行 `qwen --version`。（记录 S2561-3495/1） 把正常与异常现象都转为可判定条目，并保存到 CoAP 与 Thread/Matter 入网的证据目录；参数 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…。（记录 S2561-3495/2）

把以下内容写入 D01-new-016 的复现记录：日志样例：W (8000) coap: retransmission #4 timeout（S2561-3495）。现场记录要点：请求发往所选端点；DashScope 与自部署模型的数据条款不同，企业应选择合规区域与零留存配置；填写时附上 D01-new-016 与编号 S2561-3495。把以下内容写入 D01-new-016 的复现记录：把工具默认权限当最小授权，未审查外发与记录（S2561-3495）。

在执行记录中补充：核验 Qwen Code 官方价格/版本/许可/数据条款（2026-12-16），并由 D01-new-016 的验收清单核对（S2561-3495）。另一条可核验信息：只读/写操作权限分级并测试拒绝越界；它决定 CoAP 与 Thread/Matter 入网的排错顺序与回退点（D01-new-016 / S2561-3495）（补充：见「Qwen Code 模型路由、上下文窗口与长日志评估：从官方来源到无线项目验收」）。对 D01-new-016 的预算口径（S2561-3495）：输入 1481 token、输出 281 token、折算 USD 0.000781；伴随 0x63B1/49 B/-71 dBm/2 s 的复算参数。

事实依据来自 Qwen Code 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…。（记录 S2561-3495/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S2561-3495/4）

复核 D01-new-016 时逐字确认：核对官方文档、版本与价格/许可字段（S2561-3495）。执行模型路由、上下文窗口与长日志时注意：用网络调试任务验证命令与输出；最终由 D01-new-016 的清单核验（S2561-3495）。复核 D01-new-016 时逐字确认：计费事实：CLI 开源免费（Apache-2.0）；使用 Qwen 模型可经 DashScope/阿里云百炼按 token 计费，也可配置 OpenAI 兼容端点或本地模型；免费额度以官网为准。（D01-new-016）（S2561-3495）。示例值核对行（D01-new-016 / S2561-3495）：49 B、CRC16=0x63B1、-71 dBm、退避 2 s、token 1481/281、费用 USD 0.000781。

页面 D01-new-016 面向需要交付结果的读者：核心是 Qwen Code（CoAP 与 Thread/Matter 入网场景） 的模型路由、上下文窗口与长日志，参数按 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… 核对，种子 2561 示例：帧长 49 B、CRC16=0x63B1、RSSI -71 dBm、退避 2 s、输入约 1481 token/输出约 281 token（示例单价折算 USD 0.000781）。（记录 S2561-3495/5） 记录 D01-new-016/S2561-3495 的示例参数：49 B 帧、0x63B1 校验、-71 dBm、2 s 退避、1481/281 token（USD 0.000781）。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「Qwen Code 模型路由、上下文窗口与长日志评估：从官方来源到无线项目验收」）。（记录 S2561-3495/6）

记录 D01-new-016 的关键前提：数据条款：请求发往所选端点；DashScope 与自部署模型的数据条款不同，企业应选择合规区域与零留存配置。（D01-new-016）；对应 S2561-3495 的证据文件。把上述事实落到 CoAP 与 Thread/Matter 入网场景：平台与模型：macOS、Linux、Windows（Node.js）；支持 Qwen3-Coder 等模型、OpenAI 兼容端点与本地部署。（D01-new-016），最终以 `qwen --version` 输出复核（D01-new-016 / S2561-3495）。将权限与沙箱：默认询问工具执行与文件修改；支持 approval 模式与沙箱配置；项目规则可由 QWEN.md 提供。（D01-new-016） 列为 D01-new-016 的必填证据（编号 S2561-3495）。

## 关键要点（8 条）（D01-new-016）

1. **范围与完成定义。** 「Qwen Code 模型路由、上下文窗口与长日志评估：从官方来源到无线项目验收」的第一约束是边界：对象 Qwen Code（CoAP 与 Thread/Matter 入网场景），方法模型路由、上下文窗口与长日志，禁止把示例值当实测，任何范围外优化另立任务。记录 D01-new-016：对象 Qwen Code（CoAP 与 Thread/Matter 入网场景），方法模型路由、上下文窗口与长日志，验收命令 `qwen --version`。
2. **输入证据与上下文。** 把 Qwen Code 文档的适用版本、章节与本地 `qwen --version` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 tool-16-routing-context，来源锚点 Qwen Code 文档，算例/预算种子 2561 示例：帧长 49 B、CRC16=0x63B1、RSSI -71 dBm、退避 2 s、输入约 1481 token/输出约 281 token（示例单价折算 USD 0.000781）。
3. **事实参数与口径。** 参数与寄存器以 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项… 为准，写清单位、位宽与条件（如 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…）；涉及写 1 清除/只读位需回读确认。核验口径 D01-new-016：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D01-new-016：先执行 `qwen --version` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D01-new-016）：核验 Qwen Code 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D01-new-016）：默认询问工具执行与文件修改；支持 approval 模式与沙箱配置；项目规则可由 QWEN.md 提供。；次级风险请求发往所选端点；DashScope 与自部署模型的数据条款不同，企业应选择合规区域与零留存配置。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 2561 示例：帧长 49 B、CRC16=0x63B1、RSSI -71 dBm、退避 2 s、输入约 1481 token/输出约 281 token（示例单价折算 USD 0.000781） 记录。边界记录（D01-new-016）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D01-new-016）：下次重跑 `qwen --version`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D01-new-016）

以下命令按 CoAP 与 Thread/Matter 入网与模型路由、上下文窗口与长日志的路径改写后执行，输出与版本需保存到证据目录（记录 D01-new-016）（补充：见「Qwen Code 模型路由、上下文窗口与长日志评估：从官方来源到无线项目验收」）。

```bash
qwen --version
qwen -p "生成单元测试"
/auth 配置认证
ot-ctl state
ot-ctl dataset active -x
ot-ctl ifconfig up && ot-ctl thread start
# 证据保存与校验：种子 2561 示例：帧长 49 B、CRC16=0x63B1、RSSI -71 dBm、退避 2 s、输入约 1481 token/输出约 281 token（示例单价折算 USD 0.000781）
sha256sum evidence_D01-new-016.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-new-016）

```json
{
  "tool": "Qwen Code",
  "version": "2026-12 当前版本",
  "aspect": "模型路由、上下文窗口与长日志",
  "price_reviewed_at": "2026-12-16",
  "permission": "默认询问工具执行与文件修改；支持 approval 模式与沙箱配置；项目规则可由 QWEN.md 提供。",
  "data_terms": "请求发往所选端点；DashScope 与自部署模型的数据条款不同，企业应选择合规区域与零留存配置。",
  "limit": "支持大上下文 Qwen 模型（窗口按具体模型卡）；终端会话与文件读取受模型窗口限制，可配置压缩。"
}
```

## 检查维度对照（D01-new-016）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Qwen Code 模型路由、上下文窗口与长日志评估…」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「Qwen Code 模型路由、上下文窗口与长日志评估…」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「Qwen Code 模型路由、上下文窗口与长日志评估…」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「Qwen Code 模型路由、上下文窗口与长日志评估…」核对：核验 Qwen Code 官方价格/版本/许可/数据条款… | 是否满足「核验 Qwen Code 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `qwen --version` 输出/日志 | 通过 / 需复核（D01-new-016） |
| 检查维度 5 | 「Qwen Code 模型路由、上下文窗口与长日志评估…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `qwen --version` 输出/日志 | 通过 / 需复核（D01-new-016） |

## 时间窗口与预算（D01-new-016）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1481 token / 输出约 281 token | 按示例单价折算 USD 0.000781；种子 2561 示例：帧长 49 B、CRC16=0x63B1、RSSI -71 dBm、退避 2 s、输入约 1481 token/输出约 281 token（示例单价折算 USD 0.000781） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -71 dBm，帧长 49 B，CRC16=0x63B1 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-new-016 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D01-new-016）

- **误区 1：** 把「默认询问工具执行与文件修改；支持 approval 模式与沙箱配置；项目规则可由 QWEN.md 提供。」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-new-016）。纠正：请求发往所选端点；DashScope 与自部署模型的数据条款不同，企业应选择合规区域与零留存配置。（记录 D01-new-016）。
- **误区 2：** 未核对版本与来源就引用参数：Qwen Code 文档的适用版本/章节需与 CoAP 与 Thread/Matter 入网匹配（D01-new-016）。纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D01-new-016）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖请求发往所选端点；DashScope 与自部署模型的数据条款不同…，必须保留失败输出与 diff（D01-new-016）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-new-016）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2561 示例：帧长 49 B、CRC16=0x63B1、RSSI -71 dBm、退避 2 s、输入约 1481 token/输出约 281 token（示例单价折算 USD 0.000781） 仅作口径说明，上板需仪器与环境记录（D01-new-016）。纠正：默认询问工具执行与文件修改；支持 approval 模式与沙箱配置；项目规则可由 QWEN.md 提供。（记录 D01-new-016）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-new-016）。纠正：请求发往所选端点；DashScope 与自部署模型的数据条款不同，企业应选择合规区域与零留存配置。（记录 D01-new-016）。

## 签字前检查（D01-new-016）

- [ ] 核验 Qwen Code 官方价格/版本/许可/数据条款（2026-12-16）（D01-new-016）
- [ ] 规则文件/配置与当前版本字段一致（D01-new-016）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-new-016）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-new-016）
- [ ] 命令可复制复跑并记录退出码（D01-new-016）
- [ ] 团队席位/预算/退出迁移有记录（D01-new-016）
- [ ] 已保存 `qwen --version` 的原始输出、退出码与版本/日期（2026-12-16）（D01-new-016）
- [ ] 已核对 Qwen Code 文档的适用版本/章节并标注来源（D01-new-016）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-new-016）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-new-016）

## 相关页面（D01-new-016）

- 配套深化页：[r05-deepen-016-tool-16-routing-context-upgrade-regression.md](r05-deepen-016-tool-16-routing-context-upgrade-regression.md)
- 同模块关联：[r05-019-tool-19-upgrade-regression.md](r05-019-tool-19-upgrade-regression.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 来源与口径核对（D01-new-016）

以下来源用于「Qwen Code 模型路由、上下文窗口与长日志评估…」 口径核对（记录 D01-new-016），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Qwen Code 文档：[https://qwenlm.github.io/qwen-code-docs/](https://qwenlm.github.io/qwen-code-docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-016）
- Qwen Code 仓库：[https://github.com/QwenLM/qwen-code](https://github.com/QwenLM/qwen-code)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-016）
- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-016）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-016）

---

**上一篇**：[dsh (DeepSeek Harness) 事实卡：MCP 工具权限与数据外发（网络/](./r05-015-tool-15-mcp-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[面向联网固件团队的 Goose 团队席位、成本与退出迁移核对](./r05-017-tool-17-team-seat.md)
