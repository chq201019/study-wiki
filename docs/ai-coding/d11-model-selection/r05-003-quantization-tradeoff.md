---
title: "量化模型精度/速度取舍——面向LwIP/TCP的操作与验收"
description: "评估 GGUF/INT8/INT4 量化对协议字段、代码与中文术语准确率的影响；结合 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d11", "本地与云端模型选型", "lwip-tcp", "topic/tcp", "topic/network"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF LwIP 网络文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 791 IPv4 · https://www.rfc-editor.org/rfc/rfc791.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 768 UDP · https://www.rfc-editor.org/rfc/rfc768.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 量化模型精度/速度取舍——面向LwIP/TCP的操作与验收

「量化模型精度/速度取舍——面向LwIP/TCP的操作与验收」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D11-new-003）。本页按量化模型精度/速度取舍组织：验收命令为 `ollama show --modelfile <model>`，通过标准为「同条件对比记录」，核验日期 2026-12-16；算例口径种子 1417 示例：帧长 105 B、CRC16=0x94B9、RSSI -82 dBm、退避 4 s、输入约 337 token/输出约 577 token（示例单价折算 USD 0.000794）。

## 场景事实卡：量化模型精度/速度取舍——面向LwIP…（D11-new-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D11-new-003 |
| 主题焦点 | 评估 GGUF/INT8/INT4 量化对协议字段、代码与中文术语准确率的影响；结合 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720… · 记录 D11-new-003 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D11-new-003 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D11-new-003 |
| 主验证命令 | `ollama show --modelfile <model>` · 记录 D11-new-003 |
| 验收指标 | 同条件对比记录 · 记录 D11-new-003 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D11-new-003 |

## 协议参数与错误码速查：量化模型精度/速度取舍——面向LwIP…（D11-new-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D11-new-003） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1417 示例：帧长 105 B、CRC16=0x94B9、RSSI -82 dBm、退避 4 s、输入约 337 token/输出约 577 token（示例单价折算 USD 0.000794） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D11-new-003 的版本、链接与复查周期 |

## 可核验事实（10 条）（D11-new-003）

- **事实 1：** 量化降低显存/内存并提升速度，但可能增加事实错误（寄存器地址、字段长度、错误码）。（D11-new-003）
- **事实 2：** 用领域评估集比较 Q8_0/Q5_K_M/Q4_K_M 等版本的准确率、延迟与内存占用。（D11-new-003）
- **事实 3：** 代码/结构化输出任务对量化更敏感，需单独测 JSON 合法率与编译通过率。（D11-new-003）
- **事实 4：** 生产固定量化文件哈希与推理引擎版本，便于复现。（D11-new-003）
- **事实 5：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D11-new-003）
- **事实 6：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D11-new-003）
- **事实 7：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D11-new-003）
- **事实 8：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D11-new-003）
- **事实 9：** 评估 GGUF/INT8/INT4 量化对协议字段、代码与中文术语准确率的影响：本页采用 LwIP/TCP 协议栈与 Socket 排错作为落地对象，示例值均标注条件（D11-new-003）
- **事实 10：** 种子 1417 示例：帧长 105 B、CRC16=0x94B9、RSSI -82 dBm、退避 4 s、输入约 337 token/输出约 577 token（示例单价折算 USD 0.000794）（D11-new-003）

## 工程边界与上下文：量化模型精度/速度取舍——面向LwIP…（D11-new-003）

把「量化模型精度/速度取舍——面向LwIP/TCP的操作与验收」当作一次可复跑的小工程（D11-new-003）：对象 LwIP/TCP 协议栈与 Socket 排错，关键约束 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，并用量化模型精度/速度取舍固定变量。（记录 S1417-9896/1） 关键参数包括 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，寄存器/协议字段涉及 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S1417-9896/2）

工作底稿里应保留这一条：日志样例：E (14200) tcp: esp_transport_read: sock=54 select timeout=1000（D11-new-003 / S1417-9896）（补充：见「量化模型精度/速度取舍——面向LwIP/TCP的操作与验收」）。复核清单第 D11-new-003 项：日志样例：E (16200) lwip: mem_malloc: could not allocate pbuf（编号 S1417-9896）。工作底稿里应保留这一条：事实/JSON 指标达标（D11-new-003 / S1417-9896）。

面向 LwIP/TCP 协议栈与 Socket 排错的交叉验证：选 2–3 种量化版本与同款基础模型，与 S1417-9896 对应的日志/抓包时间窗一并归档（D11-new-003）。在执行记录中补充：记录准确率、tokens/s、内存/显存，并由 D11-new-003 的验收清单核对（S1417-9896）。对 D11-new-003 的预算口径（S1417-9896）：输入 337 token、输出 577 token、折算 USD 0.000794；伴随 0x94B9/105 B/-82 dBm/4 s 的复算参数。

如果 lwIP 2.1.x 官方文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「量化模型精度/速度取舍——面向LwIP/TCP的操作与验收」）。（记录 S1417-9896/3） 完成后把本页 D11-new-003 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S1417-9896/4）

将用领域评估集比较 Q8_0/Q5_K_M/Q4_K_M 等版本的准确率、延迟与内存占用。（D11-new-003） 列为 D11-new-003 的必填证据（编号 S1417-9896）。把上述事实落到 LwIP/TCP 协议栈与 Socket 排错场景：生产固定量化文件哈希与推理引擎版本，便于复现。（D11-new-003），最终以 `ollama show --modelfile <model>` 输出复核（D11-new-003 / S1417-9896）。对 D11-new-003 的验收而言，TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D11-new-003）；核对通过后登记 S1417-9896。记录 D11-new-003/S1417-9896 的示例参数：105 B 帧、0x94B9 校验、-82 dBm、4 s 退避、337/577 token（USD 0.000794）。

D11-new-003 记录的对象为 LwIP/TCP 协议栈与 Socket 排错，主验证命令 `ollama show --modelfile <model>`；本文用量化模型精度/速度取舍组织事实、操作与反例，种子 1417 示例：帧长 105 B、CRC16=0x94B9、RSSI -82 dBm、退避 4 s、输入约 337 token/输出约 577 token（示例单价折算 USD 0.000794）。（记录 S1417-9896/5） 对 D11-new-003 的预算口径（S1417-9896）：输入 337 token、输出 577 token、折算 USD 0.000794；伴随 0x94B9/105 B/-82 dBm/4 s 的复算参数。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「量化模型精度/速度取舍——面向LwIP/TCP的操作与验收」）。（记录 S1417-9896/6）

围绕 D11-new-003，LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D11-new-003）；该条对应记录编号 S1417-9896。结合 LwIP/TCP 协议栈与 Socket 排错的现场条件，种子 1417 示例：帧长 105 B、CRC16=0x94B9、RSSI -82 dBm、退避 4 s、输入约 337 token/输出约 577 token（示例单价折算 USD 0.000794）（D11-new-003）；在 D11-new-003 中以 `ollama show --modelfile <model>` 复验并登记 S1417-9896。把以下内容写入 D11-new-003 的复现记录：LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15、ERR_ARG=-16；TCP flags SYN/FIN/RST/PSH/ACK（S1417-9896）。

## 关键结论与口径（8 条）（D11-new-003）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `ollama show --modelfile <model>` 的退出码/摘要，再决定是否修改配置或代码。记录 D11-new-003：对象 LwIP/TCP 协议栈与 Socket 排错，方法量化模型精度/速度取舍，验收命令 `ollama show --modelfile <model>`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 lwIP 2.1.x 官方文档，噪声日志先裁剪并保留行号。本页输入标识 quantization-tradeoff，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 1417 示例：帧长 105 B、CRC16=0x94B9、RSSI -82 dBm、退避 4 s、输入约 337 token/输出约 577 token（示例单价折算 USD 0.000794）。
3. **事实参数与口径。** 引用官方来源 lwIP 2.1.x 官方文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D11-new-003：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D11-new-003：先执行 `ollama show --modelfile <model>` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D11-new-003）：同条件对比记录；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：只看速度不看事实准确率；次级风险：不同 prompt 对比不公平。两者都应写成反例/失败注入并加入回归集。反例记录（D11-new-003）：只看速度不看事实准确率；次级风险不同 prompt 对比不公平。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D11-new-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `ollama show --modelfile <model>` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D11-new-003）：下次重跑 `ollama show --modelfile <model>`，更新来源日期与遗留项清单。

## 可执行示例与模板（D11-new-003）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与量化模型精度/速度取舍的路径改写后执行，输出与版本需保存到证据目录（记录 D11-new-003）。

```bash
ollama show --modelfile <model>
llama-cli -m model.Q4_K_M.gguf -p '...' -n 128
python3 tools/bench_quant.py --models q8,q5,q4 --suite eval.json
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
# 证据保存与校验：种子 1417 示例：帧长 105 B、CRC16=0x94B9、RSSI -82 dBm、退避 4 s、输入约 337 token/输出约 577 token（示例单价折算 USD 0.000794）
sha256sum evidence_D11-new-003.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D11-new-003）

```json
{
  "topic": "quantization-tradeoff",
  "domain": "lwip-tcp",
  "steps": [
    "选 2–3 种量化版本与同款基础模型。",
    "跑事实问答/代码/JSON 三类评估。"
  ],
  "checks": [
    "同条件对比记录",
    "事实/JSON 指标达标",
    "内存/延迟可接受"
  ],
  "source": "lwIP 2.1.x 官方文档",
  "verified_at": "2026-12-16"
}
```

## 风险与证据矩阵（D11-new-003）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「量化模型精度/速度取舍——面向LwIP…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「量化模型精度/速度取舍——面向LwIP…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「量化模型精度/速度取舍——面向LwIP…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「量化模型精度/速度取舍——面向LwIP…」核对：同条件对比记录 | 是否满足「同条件对比记录」 | 命令 `ollama show --modelfile <model>` 输出/日志 | 通过 / 需复核（D11-new-003） |
| 检查维度 5 | 「量化模型精度/速度取舍——面向LwIP…」核对：事实/JSON 指标达标 | 是否满足「事实/JSON 指标达标」 | 命令 `ollama show --modelfile <model>` 输出/日志 | 通过 / 需复核（D11-new-003） |

## 成本与时间口径（D11-new-003）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 337 token / 输出约 577 token | 按示例单价折算 USD 0.000794；种子 1417 示例：帧长 105 B、CRC16=0x94B9、RSSI -82 dBm、退避 4 s、输入约 337 token/输出约 577 token（示例单价折算 USD 0.000794） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -82 dBm，帧长 105 B，CRC16=0x94B9 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D11-new-003 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D11-new-003）

- **误区 1：** 把「只看速度不看事实准确率」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D11-new-003）。纠正：不同 prompt 对比不公平（记录 D11-new-003）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D11-new-003）。纠正：忽略上下文长度变化（记录 D11-new-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖不同 prompt 对比不公平，必须保留失败输出与 diff（D11-new-003）。纠正：量化文件来源不明（记录 D11-new-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1417 示例：帧长 105 B、CRC16=0x94B9、RSSI -82 dBm、退避 4 s、输入约 337 token/输出约 577 token（示例单价折算 USD 0.000794） 仅作口径说明，上板需仪器与环境记录（D11-new-003）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D11-new-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D11-new-003）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D11-new-003）。

## 交付前自查（D11-new-003）

- [ ] 同条件对比记录（D11-new-003）
- [ ] 事实/JSON 指标达标（D11-new-003）
- [ ] 内存/延迟可接受（D11-new-003）
- [ ] 模型哈希固定（D11-new-003）
- [ ] 10% 丢包下重连/重试成功（D11-new-003）
- [ ] 任意分片下协议解析 100% 通过（D11-new-003）
- [ ] 已保存 `ollama show --modelfile <model>` 的原始输出、退出码与版本/日期（2026-12-16）（D11-new-003）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D11-new-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D11-new-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D11-new-003）

## 相关页面（D11-new-003）

- 配套深化页：[r05-deepen-003-quantization-tradeoff-capture-perm.md](r05-deepen-003-quantization-tradeoff-capture-perm.md)
- 同模块关联：[r05-006-chinese-terminology-model.md](r05-006-chinese-terminology-model.md)
- 跨模块阅读 D14：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)

## 引用来源与核验（D11-new-003）

以下来源用于「量化模型精度/速度取舍——面向LwIP/TCP的操作与验收」 口径核对（记录 D11-new-003），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-003）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-003）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-003）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-003）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-003）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-003）

---

**上一篇**：[MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析](./r05-002-long-context-pcap.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：工具调用能力选型（OTA 升级）](./r05-004-tool-calling-model.md)
