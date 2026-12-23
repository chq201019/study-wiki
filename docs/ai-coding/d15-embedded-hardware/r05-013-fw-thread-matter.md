---
title: "Thread/Matter 设备固件实现——面向CoAP/Thread的操作与验收"
description: "基于 ESP32-C6/H2 或 nRF52840 实现 Thread 节点与 Matter 配网；结合 CoAP 与 Thread/Matter 入网（ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d15", "嵌入式与硬件开发场景", "coap-thread", "topic/coap", "topic/thread"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11、Content-Format=12、Uri-Query=15、Block2=23、Block1=27；802.15.4 信道 11–26"
sources:
  - "RFC 7252 CoAP · https://www.rfc-editor.org/rfc/rfc7252.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF OpenThread 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenThread CLI 参考 · https://openthread.io/reference/cli/index · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenThread Thread 入门 · https://openthread.io/guides/thread-primer · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CSA Matter 概览 · https://csa-iot.org/all-solutions/matter/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Thread/Matter 设备固件实现——面向CoAP/Thread的操作与验收

「Thread/Matter 设备固件实现——面向CoAP/Thread的操作与验收」不假设读者已记住手册细节，因此把对象「CoAP 与 Thread/Matter 入网」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D15-new-013）。本页按 Thread/Matter 设备固件实现组织：验收命令为 `ot-ctl state`，通过标准为「节点 60 s 内 attach」，核验日期 2026-12-16；算例口径种子 6423 示例：帧长 71 B、CRC16=0x37E7、RSSI -83 dBm、退避 8 s、输入约 1143 token/输出约 303 token（示例单价折算 USD 0.000706）。

## 场景事实卡：Thread/Matter…（D15-new-013）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | CoAP 与 Thread/Matter 入网 · 记录 D15-new-013 |
| 主题焦点 | 基于 ESP32-C6/H2 或 nRF52840 实现 Thread 节点与 Matter 配网；结合 CoAP 与 Thread/Matter 入网（ESP32-C6 (Wi-Fi 6+BLE… · 记录 D15-new-013 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D15-new-013 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D15-new-013 |
| 主验证命令 | `ot-ctl state` · 记录 D15-new-013 |
| 验收指标 | 节点 60 s 内 attach · 记录 D15-new-013 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D15-new-013 |

## 协议参数与错误码速查：Thread/Matter 设备固件实现——…（D15-new-013）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D15-new-013） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6423 示例：帧长 71 B、CRC16=0x37E7、RSSI -83 dBm、退避 8 s、输入约 1143 token/输出约 303 token（示例单价折算 USD 0.000706） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D15-new-013 的版本、链接与复查周期 |

## 10 条具体事实（D15-new-013）

- **事实 1：** 确认芯片支持：ESP32-C6/H2 与 nRF52840 支持 802.15.4，ESP32-S3 不支持。（D15-new-013）
- **事实 2：** Thread 数据集（信道/PAN ID/网络密钥/ML-EID）与 Border Router 一致。（D15-new-013）
- **事实 3：** Matter 配网走 BLE commissioning 后加入 Thread/Wi-Fi，设备证书/配网码安全存储。（D15-new-013）
- **事实 4：** OpenThread CLI 与抓包验证 attach、路由与 CoAP 通信。（D15-new-013）
- **事实 5：** CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D15-new-013）
- **事实 6：** CoAP GET 的 Code 为 0.01（0x01），2.05 Content 为 0x45，4.04 Not Found 为 0x84；Code 采用 3 位 class + 5 位 detail。（D15-new-013）
- **事实 7：** CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D15-new-013）
- **事实 8：** CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27。（D15-new-013）
- **事实 9：** 基于 ESP32-C6/H2 或 nRF52840 实现 Thread 节点与 Matter 配网：本页采用 CoAP 与 Thread/Matter 入网作为落地对象，示例值均标注条件（D15-new-013）
- **事实 10：** 种子 6423 示例：帧长 71 B、CRC16=0x37E7、RSSI -83 dBm、退避 8 s、输入约 1143 token/输出约 303 token（示例单价折算 USD 0.000706）（D15-new-013）

## 适用场景与风险边界：Thread/Matter…（D15-new-013）

D15-new-013 把「Thread/Matter 设备固件实现——面向CoAP/Thread的操作与验收」当作可验证工程：对象 CoAP 与 Thread/Matter 入网，方法 Thread/Matter 设备固件实现，预算口径种子 6423 示例：帧长 71 B、CRC16=0x37E7、RSSI -83 dBm、退避 8 s、输入约 1143 token/输出约 303 token（示例单价折算 USD 0.000706）。（记录 S6423-5229/1） 若日志或抓包与预期不符，先复核 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项… 与版本信息，再调整假设（D15-new-013）。（记录 S6423-5229/2）

本页证据要求写明：选择支持 802.15.4 的芯片与 SDK，并据此记录 S6423-5229。现场记录要点：实现 Matter 设备类型/属性与配网流程；填写时附上 D15-new-013 与编号 S6423-5229。对 D15-new-013 的验收而言，Thread 数据集（信道/PAN ID/网络密钥/ML-EID）与 Border Router 一致。（D15-new-013）；核对通过后登记 S6423-5229。

结合 Thread/Matter 设备固件实现，Matter 配网走 BLE commissioning 后加入 Thread/Wi-Fi，设备证书/配网码安全存储。（D15-new-013）；若与预期不符，按 S6423-5229 回到原始证据定位（D15-new-013）。针对 Thread/Matter 设备固件实现的落地：CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D15-new-013）；把 D15-new-013 的判定结果写入 S6423-5229。本页 D15-new-013 的种子算例（S6423-5229）：帧长 71 B、CRC16=0x37E7、RSSI -83 dBm、退避 8 s、输入约 1143 token/输出约 303 token（USD 0.000706）。

团队复用时把本页的检查清单和模板放入 CoAP 与 Thread/Matter 入网的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「Thread/Matter 设备固件实现——面向CoAP/Thread的操作与验收」）。（记录 S6423-5229/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S6423-5229/4）

复核清单第 D15-new-013 项：CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D15-new-013）（编号 S6423-5229）。在 CoAP 与 Thread/Matter 入网任务里，基于 ESP32-C6/H2 或 nRF52840 实现 Thread 节点与 Matter 配网：本页采用 CoAP 与 Thread/Matter 入网作为落地对象，示例值均标注条件（D15-new-013），随后用 D15-new-013/S6423-5229 的记录对照预期。检查 D15-new-013 时不要漏掉：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留；把它对应到编号 S6423-5229 的命令输出。记录 D15-new-013/S6423-5229 的示例参数：71 B 帧、0x37E7 校验、-83 dBm、8 s 退避、1143/303 token（USD 0.000706）。

页面 D15-new-013 以 CoAP 与 Thread/Matter 入网为中心，不做范围外改动；主线 Thread/Matter 设备固件实现，种子 6423 示例：帧长 71 B、CRC16=0x37E7、RSSI -83 dBm、退避 8 s、输入约 1143 token/输出约 303 token（示例单价折算 USD 0.000706）。（记录 S6423-5229/5） 示例值核对行（D15-new-013 / S6423-5229）：71 B、CRC16=0x37E7、-83 dBm、退避 8 s、token 1143/303、费用 USD 0.000706。完成后把本页 D15-new-013 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S6423-5229/6）

复核清单第 D15-new-013 项：CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进 5 MHz（编号 S6423-5229）。结合 Thread/Matter 设备固件实现，典型故障现象：ot-ctl state 一直是 detached；若与预期不符，按 S6423-5229 回到原始证据定位（D15-new-013）。本页证据要求写明：典型故障现象：节点加入后 1 min 内掉线，并据此记录 S6423-5229。

## 交付要点（8 条）（D15-new-013）

1. **范围与完成定义。** 处理「Thread/Matter 设备固件实现——面向CoAP/Thread的操作与验收」时先固定完成定义：以 `ot-ctl state` 复跑并满足「节点 60 s 内 attach」，改动范围限定在 CoAP 与 Thread/Matter 入网，不顺手修改无关模块。记录 D15-new-013：对象 CoAP 与 Thread/Matter 入网，方法 Thread/Matter 设备固件实现，验收命令 `ot-ctl state`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 RFC 7252 CoAP，噪声日志先裁剪并保留行号。本页输入标识 fw-thread-matter，来源锚点 RFC 7252 CoAP，算例/预算种子 6423 示例：帧长 71 B、CRC16=0x37E7、RSSI -83 dBm、退避 8 s、输入约 1143 token/输出约 303 token（示例单价折算 USD 0.000706）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 6423 示例：帧长 71 B、CRC16=0x37E7、RSSI -83 dBm、退避 8 s、输入约 1143 token/输出约 303 token（示例单价折算 USD 0.000706） 仅用于说明计算口径。核验口径 D15-new-013：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `ot-ctl state` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D15-new-013：先执行 `ot-ctl state` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D15-new-013）：节点 60 s 内 attach；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D15-new-013）：用不支持 802.15.4 的 S3 做 Thread；次级风险 dataset 不一致导致无法入网。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 6423 示例：帧长 71 B、CRC16=0x37E7、RSSI -83 dBm、退避 8 s、输入约 1143 token/输出约 303 token（示例单价折算 USD 0.000706） 记录。边界记录（D15-new-013）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D15-new-013）：下次重跑 `ot-ctl state`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D15-new-013）

以下命令按 CoAP 与 Thread/Matter 入网与 Thread/Matter 设备固件实现的路径改写后执行，输出与版本需保存到证据目录（记录 D15-new-013）。

```bash
ot-ctl state
ot-ctl dataset active -x
ot-ctl router table
ot-ctl state
ot-ctl dataset active -x
# 证据保存与校验：种子 6423 示例：帧长 71 B、CRC16=0x37E7、RSSI -83 dBm、退避 8 s、输入约 1143 token/输出约 303 token（示例单价折算 USD 0.000706）
sha256sum evidence_D15-new-013.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D15-new-013）

```json
{
  "topic": "fw-thread-matter",
  "domain": "coap-thread",
  "steps": [
    "选择支持 802.15.4 的芯片与 SDK。",
    "配置 Thread dataset 与 Border Router。"
  ],
  "checks": [
    "节点 60 s 内 attach",
    "Matter 配网成功",
    "重启后自动重连"
  ],
  "source": "RFC 7252 CoAP",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D15-new-013）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Thread/Matter 设备固件实现——面向Co…」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「Thread/Matter 设备固件实现——面向Co…」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「Thread/Matter 设备固件实现——面向Co…」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「Thread/Matter 设备固件实现——面向Co…」核对：节点 60 s 内 attach | 是否满足「节点 60 s 内 attach」 | 命令 `ot-ctl state` 输出/日志 | 通过 / 需复核（D15-new-013） |
| 检查维度 5 | 「Thread/Matter 设备固件实现——面向Co…」核对：Matter 配网成功 | 是否满足「Matter 配网成功」 | 命令 `ot-ctl state` 输出/日志 | 通过 / 需复核（D15-new-013） |

## 时间窗口与预算（D15-new-013）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1143 token / 输出约 303 token | 按示例单价折算 USD 0.000706；种子 6423 示例：帧长 71 B、CRC16=0x37E7、RSSI -83 dBm、退避 8 s、输入约 1143 token/输出约 303 token（示例单价折算 USD 0.000706） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -83 dBm，帧长 71 B，CRC16=0x37E7 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D15-new-013 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D15-new-013）

- **误区 1：** 把「用不支持 802.15.4 的 S3 做 Thread」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D15-new-013）。纠正：dataset 不一致导致无法入网（记录 D15-new-013）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 7252 CoAP 的适用版本/章节需与 CoAP 与 Thread/Matter 入网匹配（D15-new-013）。纠正：配网码/证书明文打印（记录 D15-new-013）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 dataset 不一致导致无法入网，必须保留失败输出与 diff（D15-new-013）。纠正：Border Router 不在线无回退提示（记录 D15-new-013）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6423 示例：帧长 71 B、CRC16=0x37E7、RSSI -83 dBm、退避 8 s、输入约 1143 token/输出约 303 token（示例单价折算 USD 0.000706） 仅作口径说明，上板需仪器与环境记录（D15-new-013）。纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D15-new-013）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D15-new-013）。纠正：CoAP 选项 delta 编码错误导致解析失败（记录 D15-new-013）。

## 验收核对表（D15-new-013）

- [ ] 节点 60 s 内 attach（D15-new-013）
- [ ] Matter 配网成功（D15-new-013）
- [ ] 重启后自动重连（D15-new-013）
- [ ] 证书/配网码不泄露（D15-new-013）
- [ ] 节点 60 s 内 attach 成功且 state=child/router（D15-new-013）
- [ ] CoAP GET 在 2 s 内收到 2.05（D15-new-013）
- [ ] 已保存 `ot-ctl state` 的原始输出、退出码与版本/日期（2026-12-16）（D15-new-013）
- [ ] 已核对 RFC 7252 CoAP 的适用版本/章节并标注来源（D15-new-013）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D15-new-013）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D15-new-013）

## 相关页面（D15-new-013）

- 同模块关联：[r05-011-fw-nfc-ndef.md](r05-011-fw-nfc-ndef.md)
- 跨模块阅读 D18：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D17）：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)

## 来源与核验日期（D15-new-013）

以下来源用于「Thread/Matter 设备固件实现——面向CoAP…」 口径核对（记录 D15-new-013），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-013）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-013）
- OpenThread CLI 参考：[https://openthread.io/reference/cli/index](https://openthread.io/reference/cli/index)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-013）
- OpenThread Thread 入门：[https://openthread.io/guides/thread-primer](https://openthread.io/guides/thread-primer)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-013）
- CSA Matter 概览：[https://csa-iot.org/all-solutions/matter/](https://csa-iot.org/all-solutions/matter/)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-013）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-013）

---

**上一篇**：[Wi-Fi STA/AP 配网与断连场景下的ESP-NOW 组网固件实现](./r05-012-fw-esp-now-mesh.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r05-deepen-001-fw-wifi-provision-routing-context](./r05-deepen-001-fw-wifi-provision-routing-context.md)
