---
title: "深化：量化模型精度/速度取舍——面向LwIP/TCP的操作与验收——抓包/串口命令审批与沙箱"
description: "抓包/串口命令审批与沙箱：围绕「量化模型精度/速度取舍——面向LwIP/TCP的操作与验收」补充 LwIP/TCP 协议栈与 Socket 排错场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d11", "本地与云端模型选型", "lwip-tcp", "topic/tcp", "topic/network"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d11-model-selection/r05-003-quantization-tradeoff.md"
sources:
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF LwIP 网络文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 791 IPv4 · https://www.rfc-editor.org/rfc/rfc791.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 768 UDP · https://www.rfc-editor.org/rfc/rfc768.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 量化模型精度/速度取舍——面向LwIP/TCP的操作与验收——抓包/串口命令审批与沙箱

「深化：量化模型精度/速度取舍——面向LwIP/TCP的操作与验收——抓包/串口命令审批与沙箱」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D11-deepen-003）。本页按抓包/串口命令审批与沙箱组织：验收命令为 `ollama show --modelfile <model>`，通过标准为「同条件对比记录」，核验日期 2026-12-16；算例口径种子 1430 示例：帧长 118 B、CRC16=0xC2B6、RSSI -40 dBm、退避 1 s、输入约 350 token/输出约 590 token（示例单价折算 USD 0.000813）。

## 对象、参数与验收锚点：深化：量化模型精度/速度取舍——面向Lw…（D11-deepen-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D11-deepen-003 |
| 主题焦点 | 抓包/串口命令审批与沙箱：围绕「量化模型精度/速度取舍——面向LwIP/TCP的操作与验收」补充 LwIP/TCP 协议栈与 Socket 排错场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D11-deepen-003 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D11-deepen-003 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D11-deepen-003 |
| 主验证命令 | `ollama show --modelfile <model>` · 记录 D11-deepen-003 |
| 验收指标 | 同条件对比记录 · 记录 D11-deepen-003 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D11-deepen-003 |

## 关键字段与命令速查表：深化：量化模型精度/速度取舍——面向LwIP…（D11-deepen-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D11-deepen-003） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1430 示例：帧长 118 B、CRC16=0xC2B6、RSSI -40 dBm、退避 1 s、输入约 350 token/输出约 590 token（示例单价折算 USD 0.000813） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D11-deepen-003 的版本、链接与复查周期 |

## 10 条具体事实（D11-deepen-003）

- **事实 1：** 量化降低显存/内存并提升速度，但可能增加事实错误（寄存器地址、字段长度、错误码）。（D11-deepen-003）
- **事实 2：** 用领域评估集比较 Q8_0/Q5_K_M/Q4_K_M 等版本的准确率、延迟与内存占用。（D11-deepen-003）
- **事实 3：** 代码/结构化输出任务对量化更敏感，需单独测 JSON 合法率与编译通过率。（D11-deepen-003）
- **事实 4：** 生产固定量化文件哈希与推理引擎版本，便于复现。（D11-deepen-003）
- **事实 5：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D11-deepen-003）
- **事实 6：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D11-deepen-003）
- **事实 7：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D11-deepen-003）
- **事实 8：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D11-deepen-003）
- **事实 9：** 评估 GGUF/INT8/INT4 量化对协议字段、代码与中文术语准确率的影响：本页采用 LwIP/TCP 协议栈与 Socket 排错作为落地对象，示例值均标注条件（D11-deepen-003）
- **事实 10：** 种子 1430 示例：帧长 118 B、CRC16=0xC2B6、RSSI -40 dBm、退避 1 s、输入约 350 token/输出约 590 token（示例单价折算 USD 0.000813）（D11-deepen-003）

## 对象拆解与边界：深化：量化模型精度/速度取舍——面向Lw…（D11-deepen-003）

「深化：量化模型精度/速度取舍——面向LwIP/TCP的操作与验收——抓包/串口命令审批与沙箱」（D11-deepen-003）不假设读者记住手册细节，先把 LwIP/TCP 协议栈与 Socket 排错的寄存器/协议字段与抓包/串口命令审批与沙箱的观测点放到同一证据目录。（记录 S1430-5897/1） 执行顺序采用单变量：先记录基线 `ollama show --modelfile <model>`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S1430-5897/2）

在 D11-deepen-003 的证据表中补一行：TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D11-deepen-003）（编号 S1430-5897）。检查 D11-deepen-003 时不要漏掉：LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D11-deepen-003）；把它对应到编号 S1430-5897 的命令输出。现场核对项（D11-deepen-003）：种子 1430 示例：帧长 118 B、CRC16=0xC2B6、RSSI -40 dBm、退避 1 s、输入约 350 token/输出约 590 token（示例单价折算 USD 0.000813）（D11-deepen-003），同时保留 S1430-5897 的原始输出。

在 LwIP/TCP 协议栈与 Socket 排错任务里，IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B，随后用 D11-deepen-003/S1430-5897 的记录对照预期。从 LwIP/TCP 协议栈与 Socket 排错的观测点出发，握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms；D11-deepen-003 的复跑结果记入 S1430-5897。对 D11-deepen-003 的预算口径（S1430-5897）：输入 350 token、输出 590 token、折算 USD 0.000813；伴随 0xC2B6/118 B/-40 dBm/1 s 的复算参数。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 lwIP 2.1.x 官方文档的版本与访问日期（补充：见「深化：量化模型精度/速度取舍——面向LwIP/TCP的操作与验收——抓包/串口命令审批与沙箱」）。（记录 S1430-5897/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S1430-5897/4）

在 D11-deepen-003 的核查（编号 S1430-5897）中，典型故障现象：connect 返回 -1 errno=11/ECONNREFUSED。另一条可核验信息：典型故障现象：大包发送卡住/半包解析错；它决定 LwIP/TCP 协议栈与 Socket 排错的排错顺序与回退点（D11-deepen-003 / S1430-5897）。复核 D11-deepen-003 时逐字确认：日志样例：W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3（S1430-5897）。本页 S1430-5897 复算样例：0xC2B6（CRC16）、118 B 载荷、-40 dBm、1 s、350/590 token、USD 0.000813，记录于 D11-deepen-003。

本页 D11-deepen-003 的讨论边界限定在 LwIP/TCP 协议栈与 Socket 排错：不做无关 refactor，只围绕抓包/串口命令审批与沙箱收集可验证证据，种子 1430 示例：帧长 118 B、CRC16=0xC2B6、RSSI -40 dBm、退避 1 s、输入约 350 token/输出约 590 token（示例单价折算 USD 0.000813）。（记录 S1430-5897/5） 记录 D11-deepen-003/S1430-5897 的示例参数：118 B 帧、0xC2B6 校验、-40 dBm、1 s 退避、350/590 token（USD 0.000813）。遗留项须写清影响范围、临时绕过方式与到期复查日；D11-deepen-003 记录不得只留结论。（记录 S1430-5897/6）

具体到 D11-deepen-003：不同 prompt 对比不公平。结合抓包/串口命令审批与沙箱，选 2–3 种量化版本与同款基础模型；若与预期不符，按 S1430-5897 回到原始证据定位（D11-deepen-003）。把以下内容写入 D11-deepen-003 的复现记录：记录准确率、tokens/s、内存/显存（S1430-5897）。

## 关键要点（8 条）（D11-deepen-003）

1. **范围与完成定义。** 处理「深化：量化模型精度/速度取舍——面向LwIP/TCP的操作与验收——抓包/串口命令审批与沙箱」时先固定完成定义：以 `ollama show --modelfile <model>` 复跑并满足「同条件对比记录」，改动范围限定在 LwIP/TCP 协议栈与 Socket 排错，不顺手修改无关模块。记录 D11-deepen-003：对象 LwIP/TCP 协议栈与 Socket 排错，方法抓包/串口命令审批与沙箱，验收命令 `ollama show --modelfile <model>`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 quantization-tradeoff-capture-perm，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 1430 示例：帧长 118 B、CRC16=0xC2B6、RSSI -40 dBm、退避 1 s、输入约 350 token/输出约 590 token（示例单价折算 USD 0.000813）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 1430 示例：帧长 118 B、CRC16=0xC2B6、RSSI -40 dBm、退避 1 s、输入约 350 token/输出约 590 token（示例单价折算 USD 0.000813） 仅用于说明计算口径。核验口径 D11-deepen-003：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D11-deepen-003：先执行 `ollama show --modelfile <model>` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D11-deepen-003）：同条件对比记录；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D11-deepen-003）：只看速度不看事实准确率；次级风险不同 prompt 对比不公平。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D11-deepen-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `ollama show --modelfile <model>` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D11-deepen-003）：下次重跑 `ollama show --modelfile <model>`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D11-deepen-003）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与抓包/串口命令审批与沙箱的路径改写后执行，输出与版本需保存到证据目录（记录 D11-deepen-003）。

```bash
ollama show --modelfile <model>
llama-cli -m model.Q4_K_M.gguf -p '...' -n 128
python3 tools/bench_quant.py --models q8,q5,q4 --suite eval.json
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
# 证据保存与校验：种子 1430 示例：帧长 118 B、CRC16=0xC2B6、RSSI -40 dBm、退避 1 s、输入约 350 token/输出约 590 token（示例单价折算 USD 0.000813）
sha256sum evidence_D11-deepen-003.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D11-deepen-003）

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

## 判定矩阵与证据（D11-deepen-003）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：量化模型精度/速度取舍——面向LwIP…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「深化：量化模型精度/速度取舍——面向LwIP…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「深化：量化模型精度/速度取舍——面向LwIP…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「深化：量化模型精度/速度取舍——面向LwIP…」核对：同条件对比记录 | 是否满足「同条件对比记录」 | 命令 `ollama show --modelfile <model>` 输出/日志 | 通过 / 需复核（D11-deepen-003） |
| 检查维度 5 | 「深化：量化模型精度/速度取舍——面向LwIP…」核对：事实/JSON 指标达标 | 是否满足「事实/JSON 指标达标」 | 命令 `ollama show --modelfile <model>` 输出/日志 | 通过 / 需复核（D11-deepen-003） |

## 资源与成本口径（D11-deepen-003）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 350 token / 输出约 590 token | 按示例单价折算 USD 0.000813；种子 1430 示例：帧长 118 B、CRC16=0xC2B6、RSSI -40 dBm、退避 1 s、输入约 350 token/输出约 590 token（示例单价折算 USD 0.000813） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -40 dBm，帧长 118 B，CRC16=0xC2B6 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D11-deepen-003 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D11-deepen-003）

- **误区 1：** 把「只看速度不看事实准确率」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D11-deepen-003）。纠正：不同 prompt 对比不公平（记录 D11-deepen-003）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D11-deepen-003）。纠正：忽略上下文长度变化（记录 D11-deepen-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖不同 prompt 对比不公平，必须保留失败输出与 diff（D11-deepen-003）。纠正：量化文件来源不明（记录 D11-deepen-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1430 示例：帧长 118 B、CRC16=0xC2B6、RSSI -40 dBm、退避 1 s、输入约 350 token/输出约 590 token（示例单价折算 USD 0.000813） 仅作口径说明，上板需仪器与环境记录（D11-deepen-003）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D11-deepen-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D11-deepen-003）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D11-deepen-003）。

## 验收核对表（D11-deepen-003）

- [ ] 同条件对比记录（D11-deepen-003）
- [ ] 事实/JSON 指标达标（D11-deepen-003）
- [ ] 内存/延迟可接受（D11-deepen-003）
- [ ] 模型哈希固定（D11-deepen-003）
- [ ] 10% 丢包下重连/重试成功（D11-deepen-003）
- [ ] 任意分片下协议解析 100% 通过（D11-deepen-003）
- [ ] 已保存 `ollama show --modelfile <model>` 的原始输出、退出码与版本/日期（2026-12-16）（D11-deepen-003）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D11-deepen-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D11-deepen-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D11-deepen-003）

## 延伸阅读（D11-deepen-003）

- 基础页：[r05-003-quantization-tradeoff.md](r05-003-quantization-tradeoff.md)
- 同模块关联：[r05-deepen-004-tool-calling-model-mcp-perm.md](r05-deepen-004-tool-calling-model-mcp-perm.md)
- 跨模块阅读 D14：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)

## 引用来源与核验（D11-deepen-003）

以下来源用于「深化：量化模型精度/速度取舍——面向LwIP…」 口径核对（记录 D11-deepen-003），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-003）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-003）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-003）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-003）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-003）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-003）

---

**上一篇**：[MQTT 3.1.1/5 over TLS 联网与重连场景下的长上下文抓包分析——网络出口](./r05-deepen-002-long-context-pcap-egress-offline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：工具调用能力选型（OTA 升级）——MCP 工具权限与数据外发](./r05-deepen-004-tool-calling-model-mcp-perm.md)
