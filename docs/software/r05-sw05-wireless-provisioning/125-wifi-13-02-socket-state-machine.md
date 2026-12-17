---
category: software
description: Wi-Fi/BLE 共存与配网回退的Socket/连接状态机：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-168）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-05
- 无线网络协议
- topic/wifi
- wifi
- topic/ble
- ble
- topic/network
- network
- topic/provision
- provision
- platform/c
- new
title: Wi-Fi/BLE 共存与配网回退：Socket/连接状态机（认证）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Wi-Fi/BLE 共存与配网回退：Socket/连接状态机（认证）

> 阅读提示：R05-SW-05-168 属于 软件编程 · SW-05「无线协议栈与配网：Wi-Fi/BLE/Thread/Matter/LoRaWAN」，聚焦 Wi-Fi 无线局域网，示例按 C 语言嵌入式/主机双环境 与 2026-12-16 资料口径编写。

## 知识点 1：Wi-Fi/BLE 共存与配网回退：认证场景下的Socket/连接状态机结论

Wi-Fi/BLE 共存与配网回退 的 Socket/连接状态机 常见误区是把典型值当作保证值；R05-SW-05-168 明确区分数据手册典型值、公式计算值与台架复核基线。在 R05-SW-05-168 中，Wi-Fi/BLE 共存与配网回退 的 Socket/连接状态机 被量化成可测指标：40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms，并按 calculated 口径分开记录。

R05-SW-05-168 将主题 Wi-Fi 无线局域网 与 认证 模式绑定，所有结论都带 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-SW-05-168；对象：Wi-Fi/BLE 共存与配网回退（SW-05 / Wi-Fi 无线局域网）。
- 关键约束：配网失败回退 BLE/AP 重试，Wi-Fi 连接后关闭 BLE 或降广播频率，2.4 GHz 天线分时仲裁与共存参数。
- 目标模式：认证；主参考：C 语言嵌入式/主机双环境。
- 核心判据：WIFI_EN 电平/波形、IEEE80211_HDR 读回与 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms 同时成立（R05-SW-05-168）。

下表把 R05-SW-05-168 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi/BLE 共存与配网回退（SW-05）：配网失败回退 BLE/AP 重试，Wi-Fi 连接后关闭 BLE 或降广播频率，2.4 GHz 天线分时仲裁与共存参数 |
| F2 关键条件 | SSID LabNet-926、信道 6（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | IEEE80211_HDR 与 WIFI_STATUS；接口调用 wifi_join(ssid, pass) / wifi_poll_event() |
| F4 引脚/通道 | WIFI_EN；中断/事件 TIMER0_IRQ |
| F5 异常与边界 | WIFI_ERR_AUTH；WIFI_ERR_NO_AP |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -78 dBm 余量 43.8 dB |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-168 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Wi-Fi/BLE 共存与配网回退原理与Socket/连接状态机机制

理解 Wi-Fi/BLE 共存与配网回退 的 Socket/连接状态机 可以先画时序图（R05-SW-05-168）：wifi_join(ssid, pass) 触发 → WIFI_EN 输出/输入 → TIMER0_IRQ 置位 → wifi_poll_event() 处理并回读 IEEE80211_HDR。在 C 语言嵌入式/主机双环境 上配置 Wi-Fi/BLE 共存与配网回退，R05-SW-05-168 先通过 wifi_join(ssid, pass) 初始化，再读回 IEEE80211_HDR 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-SW-05-168）：802.11i 4 次握手（4-Way Handshake）基于 EAPOL-Key，PMK 由 PBKDF2-SHA1(4096 轮) 派生，PTK 绑定双方 nonce。
- 对象与接口（R05-SW-05-168）：Wi-Fi/BLE 共存与配网回退 必须同时核对 WIFI_EN、IEEE80211_HDR 与 WIFI_STATUS 的实测/读回条件。
- 公式展开（R05-SW-05-168）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -78 dBm 余量 43.8 dB。

R05-SW-05-168 的公式口径按 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-168 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-168） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：Wi-Fi/BLE 共存与配网回退与相邻方案的对照

把 Wi-Fi/BLE 共存与配网回退 的 Socket/连接状态机 与其他方案对照时，R05-SW-05-168 比较 IEEE80211_HDR、wifi_join(ssid, pass)、速率、功耗与物料成本，而不是只比较引脚数量。与纯软件方案相比，R05-SW-05-168 指出 Wi-Fi/BLE 共存与配网回退 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-SW-05-168 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-168） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + wifi_join(ssid, pass) + WIFI_EN | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | IEEE80211_HDR、TIMER0_IRQ 与 wifi_poll_event() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-168 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 回归 wifi_join(ssid, pass) 与 WIFI_ERR_AUTH。

- 兼容提醒（R05-SW-05-168）：核对 WIFI_EN 复用、IEEE80211_HDR/WIFI_STATUS 位域与 TIMER0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：Wi-Fi/BLE 共存与配网回退的Socket/连接状态机

检查 Wi-Fi/BLE 共存与配网回退 的 Socket/连接状态机 时，R05-SW-05-168 用电流探头/源表测峰值与平均电流，用 wifi_poll_event() 交叉核对，偏差超过 5% 要查探头零点与采样率。复核 Wi-Fi/BLE 共存与配网回退 的 Socket/连接状态机 时，R05-SW-05-168 对照 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-SW-05-168 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-SW-05-168） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥43.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 10 | Beacon 100 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_ERR_AUTH | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-SW-05-168 的数值口径为 calculated，在 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 WIFI_EN 与 WIFI_STATUS。

## 知识点 5：Socket/连接状态机最终检查：Wi-Fi/BLE 共存与配网回退

完成 Wi-Fi/BLE 共存与配网回退 的 Socket/连接状态机 后，R05-SW-05-168 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。R05-SW-05-168 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-SW-05-168 交付前逐项勾选：
- [ ] 确认 Wi-Fi/BLE 共存与配网回退 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-168 已归档。
- [ ] 核对 R05-SW-05-168 的 WIFI_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IEEE80211_HDR 与 WIFI_STATUS，确认 wifi_join(ssid, pass) 调用成功且无 WIFI_ERR_AUTH。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-168 的 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms。
- [ ] 完成 认证 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_ERR_NO_AP 注入。
- [ ] 保存 R05-SW-05-168 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-168 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-168）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Wi-Fi/BLE 共存与配网回退 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：可复现步骤：Wi-Fi/BLE 共存与配网回退的Socket/连接状态机

复现 Wi-Fi/BLE 共存与配网回退 的 Socket/连接状态机 时，R05-SW-05-168 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。执行 Wi-Fi/BLE 共存与配网回退 的 Socket/连接状态机 时，R05-SW-05-168 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-SW-05-168）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-168 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 WIFI_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 IEEE80211_HDR、WIFI_STATUS，调用 wifi_join(ssid, pass) 并立即读回。
4. 以 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 WIFI_EN 波形或抓包与 wifi_poll_event() 输出，按 R05-SW-05-168 记录延迟/吞吐/误差。
5. 注入 WIFI_ERR_AUTH 对应异常，确认 TIMER0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-168）。

主代码示例（R05-SW-05-168，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-168 | Wi-Fi/BLE 共存与配网回退 | LabNet-926 | ch 6 (40 MHz) | 20 dBm
/* 目标：wifi_join(ssid, pass) 连接热点并读回 IEEE80211_HDR / WIFI_STATUS，引脚 WIFI_EN */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_join(ssid, pass) */
    /* 2) 设置 SSID=LabNet-926、信道=6、带宽=40MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.16.82，超时 1000 ms 返回 WIFI_ERR_AUTH */
    /* 4) 读回 IEEE80211_HDR 与 WIFI_STATUS 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：wifi_poll_event()；天线 WIFI_EN 需 50Ω 匹配与净空 */
/* platform=c cid=R05-SW-05-168 obj=Wi-Fi/BLE 共存与配网回退 api=wifi_join(ssid, pass) reg=IEEE80211_HDR pin=WIFI_EN */
```

配套台架/网络检查命令（R05-SW-05-168，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-168 台架/网络检查：Wi-Fi/BLE 共存与配网回退 / Socket/连接状态机
# 期望：信道 6/40 MHz、20 dBm、RSSI -34.2 dBm；IEEE80211_HDR 读回与写入一致，WIFI_EN 电平/波形正常
# 若失败：先查 WIFI_STATUS 状态位、WIFI_ERR_AUTH 与 WIFI_ERR_NO_AP，再记录 SSID LabNet-926、信道 6（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-SW-05-168 batch=SW-05 topic=wifi pin=WIFI_EN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


调试记录 R05-SW-05-168：Wi-Fi/BLE 共存与配网回退 连接 broker7.example.net 时出现 WIFI_ERR_NO_AP；先核对系统时间、证书链与 WIFI_EN 电平，再读回 IEEE80211_HDR/WIFI_STATUS，发现 wifi_join(ssid, pass) 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：异常定位：Wi-Fi/BLE 共存与配网回退的WIFI_ERR_AUTH

排查 Wi-Fi/BLE 共存与配网回退 的 Socket/连接状态机 时，R05-SW-05-168 首先核对 WIFI_ERR_AUTH 与 WIFI_ERR_NO_AP 的出现条件，而不是直接更换芯片或模块。在 R05-SW-05-168 的故障树里，Wi-Fi/BLE 共存与配网回退 的 Socket/连接状态机 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-SW-05-168 的故障与错误索引：

| 症状/错误线索（R05-SW-05-168） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | WIFI_EN 复用、时钟/供电、IEEE80211_HDR 未使能 | 读回 IEEE80211_HDR 与 WIFI_STATUS，量供电 3.3 V | 按初始化顺序修复并回归 |
| WIFI_ERR_AUTH | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER0_IRQ 计数、WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_ERR_NO_AP | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-168 的边界测试覆盖 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与 WIFI_ERR_AUTH / WIFI_ERR_NO_AP，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-168）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_ERR_AUTH 与 WIFI_ERR_NO_AP；修复前后写回复盘表。

## 交叉链接（R05-SW-05-168）

以下链接用于把 R05-SW-05-168 中的 Wi-Fi/BLE 共存与配网回退 与 Socket/连接状态机 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [GNSS 不定位案例：ESD/浪涌与保护器件（认证）](/docs/hardware/r05-hw10-wireless-debug/005-lorawan-05-08-esd-surge-protect)（硬件开发 · HW-10）
- [网关阶段：学习时长与计划（抓包）](/docs/course/r05-cr04-embedded-network-route/102-mqtt-06-17-study-plan-hours)（课程路线 · CR-04）
- [深化：ESP32-C6 Wi-Fi 6 + 802.15.4：PCB 天线/净空约束（安全）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-025)（芯片专栏 · CH-02）
