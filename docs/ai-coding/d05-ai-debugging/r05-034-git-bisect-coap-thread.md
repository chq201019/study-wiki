---
title: "AI 辅助调试——CoAP 与 Thread/Matter 入网×Git Bisect 二分定位"
description: "CoAP 与 Thread/Matter 入网场景下的Git Bisect 二分定位：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "coap-thread", "topic/coap", "topic/thread"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "RFC 7252 CoAP · https://www.rfc-editor.org/rfc/rfc7252.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF OpenThread 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenThread CLI 参考 · https://openthread.io/reference/cli/index · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenThread Thread 入门 · https://openthread.io/guides/thread-primer · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CSA Matter 概览 · https://csa-iot.org/all-solutions/matter/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# AI 辅助调试——CoAP 与 Thread/Matter 入网×Git Bisect 二分定位

「AI 辅助调试——CoAP 与 Thread/Matter 入网×Git Bisect 二分定位」不假设读者已记住手册细节，因此把对象「CoAP 与 Thread/Matter 入网」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-034）。本页按 Git Bisect 二分定位组织：验收命令为 `ot-ctl state`，通过标准为「找到最近可用的 good 标签/提交与当前 bad 提交（补充：见「AI 辅助调试——CoAP 与 Thread/Matter 入网×Git Bisect 二分定位」）。」，核验日期 2026-12-16；算例口径种子 8343 示例：帧长 71 B、CRC16=0xE767、RSSI -78 dBm、退避 8 s、输入约 1663 token/输出约 303 token（示例单价折算 USD 0.000862）。

## 事实速查与参数表：AI 辅助调试——CoAP 与…（D05-new-034）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | CoAP 与 Thread/Matter 入网 · 记录 D05-new-034 |
| 主题焦点 | CoAP 与 Thread/Matter 入网场景下的Git Bisect 二分定位：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-034 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D05-new-034 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D05-new-034 |
| 主验证命令 | `ot-ctl state` · 记录 D05-new-034 |
| 验收指标 | 找到最近可用的 good 标签/提交与当前 bad 提交。· 记录 D05-new-034 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D05-new-034 |

## 参数、时序与日志速查：AI 辅助调试——CoAP 与 Thread…（D05-new-034）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D05-new-034） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8343 示例：帧长 71 B、CRC16=0xE767、RSSI -78 dBm、退避 8 s、输入约 1663 token/输出约 303 token（示例单价折算 USD 0.000862） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-034 的版本、链接与复查周期 |

## 具体事实（10 项）（D05-new-034）

- **事实 1：** CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D05-new-034）
- **事实 2：** CoAP GET 的 Code 为 0.01（0x01），2.05 Content 为 0x45，4.04 Not Found 为 0x84；Code 采用 3 位 class + 5 位 detail。（D05-new-034）
- **事实 3：** CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D05-new-034）
- **事实 4：** CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27。（D05-new-034）
- **事实 5：** CoAP 默认 ACK_TIMEOUT=2 s、ACK_RANDOM_FACTOR=1.5、MAX_RETRANSMIT=4，推导 EXCHANGE_LIFETIME=247 s。（D05-new-034）
- **事实 6：** git bisect start；git bisect bad <当前>；git bisect good <基线> 后每轮检出中点版本验证。（D05-new-034）
- **事实 7：** 自动化 bisect 用 git bisect run ./verify.sh，脚本退出 125 表示跳过、0 表示 good、1 表示 bad。（D05-new-034）
- **事实 8：** 验证脚本应在失败时保存日志与 pcap，并对编译/烧录超时返回 125 而非误判。（D05-new-034）
- **事实 9：** 二分前固定工具链与依赖锁定（Cargo.lock/package-lock/idf component lock）。（D05-new-034）
- **事实 10：** 种子 8343 示例：帧长 71 B、CRC16=0xE767、RSSI -78 dBm、退避 8 s、输入约 1663 token/输出约 303 token（示例单价折算 USD 0.000862）（D05-new-034）

## 问题背景与适用边界：AI 辅助调试——CoAP 与…（D05-new-034）

本页 D05-new-034 处理「AI 辅助调试——CoAP 与 Thread/Matter 入网×Git Bisect 二分定位」，对象锁定为 CoAP 与 Thread/Matter 入网，方法以 Git Bisect 二分定位为主线，先固定种子 8343 示例：帧长 71 B、CRC16=0xE767、RSSI -78 dBm、退避 8 s、输入约 1663 token/输出约 303 token（示例单价折算 USD 0.000862）。（记录 S8343-0692/1） 把正常与异常现象都转为可判定条目，并保存到 CoAP 与 Thread/Matter 入网的证据目录；参数 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…。（记录 S8343-0692/2）

现场核对项（D05-new-034）：查看该提交 diff 与测试，修复并在同用例上回归，同时保留 S8343-0692 的原始输出。本页证据要求写明：CoAP GET 的 Code 为 0.01（0x01），2.05 Content 为 0x45，4.04 Not Found 为 0x84；Code 采用 3 位 class + 5 位 detail（补充：见「AI 辅助调试——CoAP 与 Thread/Matter 入网×Git Bisect 二分定位」）。（D05-new-034），并据此记录 S8343-0692。将 CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27。（D05-new-034） 列为 D05-new-034 的必填证据（编号 S8343-0692）。

从风险控制角度，CoAP 默认 ACK_TIMEOUT=2 s、ACK_RANDOM_FACTOR=1.5、MAX_RETRANSMIT=4，推导 EXCHANGE_LIFETIME=247 s（补充：见「AI 辅助调试——CoAP 与 Thread/Matter 入网×Git Bisect 二分定位」）。（D05-new-034）；在 D05-new-034 中把它写成失败注入或回归用例（S8343-0692）。针对 Git Bisect 二分定位的落地：自动化 bisect 用 git bisect run ./verify.sh，脚本退出 125 表示跳过、0 表示 good、1 表示 bad。（D05-new-034）；把 D05-new-034 的判定结果写入 S8343-0692。对 D05-new-034 的预算口径（S8343-0692）：输入 1663 token、输出 303 token、折算 USD 0.000862；伴随 0xE767/71 B/-78 dBm/8 s 的复算参数。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 RFC 7252 CoAP 的版本与访问日期（补充：见「AI 辅助调试——CoAP 与 Thread/Matter 入网×Git Bisect 二分定位」）。（记录 S8343-0692/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S8343-0692/4）

复核清单第 D05-new-034 项：二分前固定工具链与依赖锁定（Cargo.lock/package-lock/idf component lock）。（D05-new-034）（编号 S8343-0692）。结合 Git Bisect 二分定位，CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留；若与预期不符，按 S8343-0692 回到原始证据定位（D05-new-034）。把以下内容写入 D05-new-034 的复现记录：CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进 5 MHz（S8343-0692）。本页 S8343-0692 复算样例：0xE767（CRC16）、71 B 载荷、-78 dBm、8 s、1663/303 token、USD 0.000862，记录于 D05-new-034。

围绕「AI 辅助调试——CoAP 与 Thread/Matter 入网×Git Bisect 二分定位」（记录 D05-new-034），工程对象是 CoAP 与 Thread/Matter 入网，本轮用 Git Bisect 二分定位把现象、证据与验收拆成可复跑步骤，种子 8343 示例：帧长 71 B、CRC16=0xE767、RSSI -78 dBm、退避 8 s、输入约 1663 token/输出约 303 token（示例单价折算 USD 0.000862）。（记录 S8343-0692/5） 本页 S8343-0692 复算样例：0xE767（CRC16）、71 B 载荷、-78 dBm、8 s、1663/303 token、USD 0.000862，记录于 D05-new-034。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「AI 辅助调试——CoAP 与 Thread/Matter 入网×Git Bisect 二分定位」）。（记录 S8343-0692/6）

在 D05-new-034 的证据表中补一行：典型故障现象：ot-ctl state 一直是 detached（编号 S8343-0692）。在执行记录中补充：典型故障现象：节点加入后 1 min 内掉线，并由 D05-new-034 的验收清单核对（S8343-0692）。把以下内容写入 D05-new-034 的复现记录：日志样例：I (5001) ot: radio: channel=15 panid=0x1a2b（S8343-0692）。

## 操作要点（8 条）（D05-new-034）

1. **范围与完成定义。** 「AI 辅助调试——CoAP 与 Thread/Matter 入网×Git Bisect 二分定位」的第一约束是边界：对象 CoAP 与 Thread/Matter 入网，方法 Git Bisect 二分定位，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-new-034：对象 CoAP 与 Thread/Matter 入网，方法 Git Bisect 二分定位，验收命令 `ot-ctl state`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 RFC 7252 CoAP，噪声日志先裁剪并保留行号。本页输入标识 git-bisect-coap-thread，来源锚点 RFC 7252 CoAP，算例/预算种子 8343 示例：帧长 71 B、CRC16=0xE767、RSSI -78 dBm、退避 8 s、输入约 1663 token/输出约 303 token（示例单价折算 USD 0.000862）。
3. **事实参数与口径。** 参数与寄存器以 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项… 为准，写清单位、位宽与条件（如 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-new-034：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-new-034：先执行 `ot-ctl state` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D05-new-034）：找到最近可用的 good 标签/提交与当前 bad 提交。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D05-new-034）：Thread 数据集（信道/PAN ID/网络密钥）不一致；次级风险 CoAP 选项 delta 编码错误导致解析失败。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 8343 示例：帧长 71 B、CRC16=0xE767、RSSI -78 dBm、退避 8 s、输入约 1663 token/输出约 303 token（示例单价折算 USD 0.000862） 记录。边界记录（D05-new-034）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `ot-ctl state` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-new-034）：下次重跑 `ot-ctl state`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D05-new-034）

以下命令按 CoAP 与 Thread/Matter 入网与 Git Bisect 二分定位的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-034）（补充：见「AI 辅助调试——CoAP 与 Thread/Matter 入网×Git Bisect 二分定位」）。

```bash
ot-ctl state
ot-ctl dataset active -x
ot-ctl ifconfig up && ot-ctl thread start
ot-ctl router table && ot-ctl child table
ot-ctl netstat -u
# Git Bisect 二分定位 记录：找到最近可用的 good 标签/提交与当前 bad 提交。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 8343 示例：帧长 71 B、CRC16=0xE767、RSSI -78 dBm、退避 8 s、输入约 1663 token/输出约 303 token（示例单价折算 USD 0.000862）
sha256sum evidence_D05-new-034.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-034）

```text
# 观测点：OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端
# 假设 1：Thread 数据集（信道/PAN ID/网络密钥）不一致
# 假设 2：CoAP 选项 delta 编码错误导致解析失败
# 预期日志样例：I (2330) openthread: State: detached -> child
# 注入/回退：改错 channel → 采集证据 → 恢复环境
# 判定：节点 60 s 内 attach 成功且 state=child/router
# 方法要点：找到最近可用的 good 标签/提交与当前 bad 提交。；编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。
```

## 检查维度对照（D05-new-034）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「AI 辅助调试——CoAP 与 Thread…」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「AI 辅助调试——CoAP 与 Thread…」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「AI 辅助调试——CoAP 与 Thread…」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「AI 辅助调试——CoAP 与 Thread…」核对：找到最近可用的 good 标签/提交与当前 bad 提交。| 是否满足「找到最近可用的 good 标签/提交与当前 bad 提交。」 | 命令 `ot-ctl state` 输出/日志 | 通过 / 需复核（D05-new-034） |
| 检查维度 5 | 「AI 辅助调试——CoAP 与 Thread…」核对：编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本… | 是否满足「编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。」 | 命令 `ot-ctl state` 输出/日志 | 通过 / 需复核（D05-new-034） |

## 成本与时间口径（D05-new-034）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1663 token / 输出约 303 token | 按示例单价折算 USD 0.000862；种子 8343 示例：帧长 71 B、CRC16=0xE767、RSSI -78 dBm、退避 8 s、输入约 1663 token/输出约 303 token（示例单价折算 USD 0.000862） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -78 dBm，帧长 71 B，CRC16=0xE767 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-034 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D05-new-034）

- **误区 1：** 把「Thread 数据集（信道/PAN ID/网络密钥）不一致」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-034）。纠正：CoAP 选项 delta 编码错误导致解析失败（记录 D05-new-034）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 7252 CoAP 的适用版本/章节需与 CoAP 与 Thread/Matter 入网匹配（D05-new-034）。纠正：UDP 5683 被防火墙或 NAT 阻断（记录 D05-new-034）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 CoAP 选项 delta 编码错误导致解析失败，必须保留失败输出与 diff（D05-new-034）。纠正：verify 脚本噪声大导致误判；未清理构建缓存把旧固件烧进去（记录 D05-new-034）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8343 示例：帧长 71 B、CRC16=0xE767、RSSI -78 dBm、退避 8 s、输入约 1663 token/输出约 303 token（示例单价折算 USD 0.000862） 仅作口径说明，上板需仪器与环境记录（D05-new-034）。纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D05-new-034）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-034）。纠正：CoAP 选项 delta 编码错误导致解析失败（记录 D05-new-034）。

## 核对清单（D05-new-034）

- [ ] 找到最近可用的 good 标签/提交与当前 bad 提交。（D05-new-034）
- [ ] 编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。（D05-new-034）
- [ ] 运行 git bisect run 自动定位首个坏提交。（D05-new-034）
- [ ] 查看该提交 diff 与测试，修复并在同用例上回归。（D05-new-034）
- [ ] 节点 60 s 内 attach 成功且 state=child/router（D05-new-034）
- [ ] CoAP GET 在 2 s 内收到 2.05（D05-new-034）
- [ ] 已保存 `ot-ctl state` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-034）
- [ ] 已核对 RFC 7252 CoAP 的适用版本/章节并标注来源（D05-new-034）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-034）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-034）

## 相关页面（D05-new-034）

- 配套深化页：[r05-deepen-034-git-bisect-coap-thread-handoff.md](r05-deepen-034-git-bisect-coap-thread-handoff.md)
- 同模块关联：[r05-063-core-dump-packet-capture.md](r05-063-core-dump-packet-capture.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与访问日期（D05-new-034）

以下来源用于「AI 辅助调试——CoAP 与 Thread/Matter…」 口径核对（记录 D05-new-034），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「AI 辅助调试——CoAP 与 Thread/Matter 入网×Git Bisect 二分定位」）。

- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-034）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-034）
- OpenThread CLI 参考：[https://openthread.io/reference/cli/index](https://openthread.io/reference/cli/index)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-034）
- OpenThread Thread 入门：[https://openthread.io/guides/thread-primer](https://openthread.io/guides/thread-primer)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-034）
- CSA Matter 概览：[https://csa-iot.org/all-solutions/matter/](https://csa-iot.org/all-solutions/matter/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-034）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-034）

---

**上一篇**：[Core Dump 与回溯分析：CoAP 与 Thread/Matter 入网场景的操作与验收](./r05-033-core-dump-coap-thread.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[CoAP 与 Thread/Matter 入网假设清单与单变量实验：证据、命令与回归](./r05-035-hypothesis-loop-coap-thread.md)
