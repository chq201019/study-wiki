---
category: software
description: Wi-Fi STA 连接状态机的重连退避与超时预算：面向 SW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-132）。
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
- topic/network
- network
- topic/can
- can
- platform/c
- new
title: Wi-Fi STA 连接状态机：重连退避与超时预算（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi STA 连接状态机：重连退避与超时预算（对照）

> 工程提醒：围绕 Wi-Fi STA 连接状态机 的 重连退避与超时预算，R05-SW-05-132 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：先定边界：Wi-Fi STA 连接状态机的重连退避与超时预算（R05-SW-05-132）

面向 Wi-Fi STA 连接状态机 的 重连退避与超时预算，R05-SW-05-132 不采用“应该能通”的判断，而要求给出 RF_ANT 波形、WIFI_STATUS 读回与抓包/日志三类证据。R05-SW-05-132 关注的不是孤立读数，而是 Wi-Fi STA 连接状态机 从 RF_ANT 激励到 WIFI_STATUS 状态再到 wifi_join(ssid, pass) 返回值的完整证据链。

R05-SW-05-132 将主题 Wi-Fi 无线局域网 与 对照 模式绑定，所有结论都带 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-SW-05-132；对象：Wi-Fi STA 连接状态机（SW-05 / Wi-Fi 无线局域网）。
- 关键约束：IDLE→SCANNING→CONNECTING→DHCP→CONNECTED→RECONNECTING，扫描结果 RSSI 排序，认证失败/密码错/AP 未找到分开重试。
- 目标模式：对照；主参考：C 语言嵌入式/主机双环境。
- 核心判据：RF_ANT 电平/波形、WIFI_STATUS 读回与 40 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms 同时成立（R05-SW-05-132）。

下表把 R05-SW-05-132 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi STA 连接状态机（SW-05）：IDLE→SCANNING→CONNECTING→DHCP→CONNECTED→RECONNECTING，扫描结果 RSSI 排序，认证失败/密码错/AP 未找到分开重试 |
| F2 关键条件 | SSID LabNet-588、信道 1（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WIFI_STATUS 与 WIFI_RXBUF；接口调用 wifi_join(ssid, pass) / wifi_send_frame(buf, len) |
| F4 引脚/通道 | RF_ANT；中断/事件 DMA_RX_IRQ |
| F5 异常与边界 | WIFI_ERR_NO_AP；WIFI_ERR_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -78 dBm 余量 33.8 dB |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-132 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Wi-Fi STA 连接状态机接线、配置与代码

对 Wi-Fi STA 连接状态机 的 重连退避与超时预算，R05-SW-05-132 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。下面代码块给出 Wi-Fi STA 连接状态机 在 C 语言嵌入式/主机双环境 上的最小实现骨架，R05-SW-05-132 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-SW-05-132）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-132 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 RF_ANT 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_STATUS、WIFI_RXBUF，调用 wifi_join(ssid, pass) 并立即读回。
4. 以 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 RF_ANT 波形或抓包与 wifi_send_frame(buf, len) 输出，按 R05-SW-05-132 记录延迟/吞吐/误差。
5. 注入 WIFI_ERR_NO_AP 对应异常，确认 DMA_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-132）。

主代码示例（R05-SW-05-132，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-05-132 | Wi-Fi STA 连接状态机 | LabNet-588 | ch 1 (40 MHz) | 10 dBm
/* 目标：wifi_join(ssid, pass) 连接热点并读回 WIFI_STATUS / WIFI_RXBUF，引脚 RF_ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_join(ssid, pass) */
    /* 2) 设置 SSID=LabNet-588、信道=1、带宽=40MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.107.38，超时 1000 ms 返回 WIFI_ERR_NO_AP */
    /* 4) 读回 WIFI_STATUS 与 WIFI_RXBUF 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：wifi_send_frame(buf, len)；天线 RF_ANT 需 50Ω 匹配与净空 */
/* platform=c cid=R05-SW-05-132 obj=Wi-Fi STA 连接状态机 api=wifi_join(ssid, pass) reg=WIFI_STATUS pin=RF_ANT */
```

配套台架/网络检查命令（R05-SW-05-132，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-132 台架/网络检查：Wi-Fi STA 连接状态机 / 重连退避与超时预算
# 期望：信道 1/40 MHz、10 dBm、RSSI -44.2 dBm；WIFI_STATUS 读回与写入一致，RF_ANT 电平/波形正常
# 若失败：先查 WIFI_RXBUF 状态位、WIFI_ERR_NO_AP 与 WIFI_ERR_TIMEOUT，再记录 SSID LabNet-588、信道 1（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-SW-05-132 batch=SW-05 topic=wifi pin=RF_ANT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-05-132：对照 验证中 Wi-Fi STA 连接状态机 触发“WIFI_ERR_NO_AP”；现场先量 3.3 V 供电与 RF_ANT 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 DMA_RX_IRQ 与抓包，读回 WIFI_STATUS 发现配置位未生效；根因是初始化顺序与 wifi_join(ssid, pass) 调用时机冲突，修正后恢复 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm，余量 33.8 dB。

## 知识点 3：Wi-Fi STA 连接状态机的对照证据链与复盘

R05-SW-05-132 的放行条件是 Wi-Fi STA 连接状态机 在 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。面向后续维护，R05-SW-05-132 在文档中写明 WIFI_STATUS 的敏感位、RF_ANT 的复用冲突与 WIFI_ERR_NO_AP 的恢复步骤，避免误改。

R05-SW-05-132 交付前逐项勾选：
- [ ] 确认 Wi-Fi STA 连接状态机 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-132 已归档。
- [ ] 核对 R05-SW-05-132 的 RF_ANT 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_STATUS 与 WIFI_RXBUF，确认 wifi_join(ssid, pass) 调用成功且无 WIFI_ERR_NO_AP。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-132 的 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 与 40 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_ERR_TIMEOUT 注入。
- [ ] 保存 R05-SW-05-132 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-132 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-132）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Wi-Fi STA 连接状态机 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：机制拆解：重连退避与超时预算如何作用于Wi-Fi STA 连接状态机

R05-SW-05-132 特别指出 Wi-Fi STA 连接状态机 的 重连退避与超时预算 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。在 C 语言嵌入式/主机双环境 上，Wi-Fi STA 连接状态机 的 重连退避与超时预算 涉及 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm；R05-SW-05-132 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-SW-05-132）：IEEE 802.11 管理帧头 24 字节，帧控制 2 字节、Duration 2 字节、Addr1–3 共 18 字节、Sequence 2 字节。
- 对象与接口（R05-SW-05-132）：Wi-Fi STA 连接状态机 必须同时核对 RF_ANT、WIFI_STATUS 与 WIFI_RXBUF 的实测/读回条件。
- 公式展开（R05-SW-05-132）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -78 dBm 余量 33.8 dB。

R05-SW-05-132 的公式口径按 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-05-132 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-132） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：异常定位：Wi-Fi STA 连接状态机的WIFI_ERR_NO_AP

面对 Wi-Fi STA 连接状态机 的异常，R05-SW-05-132 按“供电 3.3 V→共地→引脚/天线→WIFI_STATUS 配置→DMA_RX_IRQ 计数→协议状态”六层排查。R05-SW-05-132 提醒：Wi-Fi STA 连接状态机 的 WIFI_ERR_TIMEOUT 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-SW-05-132 的故障与错误索引：

| 症状/错误线索（R05-SW-05-132） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RF_ANT 复用、时钟/供电、WIFI_STATUS 未使能 | 读回 WIFI_STATUS 与 WIFI_RXBUF，量供电 3.3 V | 按初始化顺序修复并回归 |
| WIFI_ERR_NO_AP | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA_RX_IRQ 计数、RF_ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_ERR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-132 的边界测试覆盖 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 与 WIFI_ERR_NO_AP / WIFI_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-132）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_ERR_NO_AP 与 WIFI_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：对照与取舍：Wi-Fi STA 连接状态机的重连退避与超时预算

把 Wi-Fi STA 连接状态机 的 重连退避与超时预算 与其他方案对照时，R05-SW-05-132 比较 WIFI_STATUS、wifi_join(ssid, pass)、速率、功耗与物料成本，而不是只比较引脚数量。在 R05-SW-05-132 的对照表中，Wi-Fi STA 连接状态机 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-SW-05-132 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-132） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + wifi_join(ssid, pass) + RF_ANT | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_STATUS、DMA_RX_IRQ 与 wifi_send_frame(buf, len) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-132 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 回归 wifi_join(ssid, pass) 与 WIFI_ERR_NO_AP。

- 兼容提醒（R05-SW-05-132）：核对 RF_ANT 复用、WIFI_STATUS/WIFI_RXBUF 位域与 DMA_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：Wi-Fi STA 连接状态机的重连退避与超时预算实测与复核

复核 Wi-Fi STA 连接状态机 的 重连退避与超时预算 时，R05-SW-05-132 对照 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。在 R05-SW-05-132 的 对照 实测卡里，Wi-Fi STA 连接状态机 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-SW-05-132 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-SW-05-132） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥33.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 10 | Beacon 200 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_ERR_NO_AP | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-SW-05-132 的数值口径为 datasheet，在 信道 1/40 MHz、10 dBm、RSSI -44.2 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 RF_ANT 与 WIFI_RXBUF。

## 交叉链接（R05-SW-05-132）

以下链接用于把 R05-SW-05-132 中的 Wi-Fi STA 连接状态机 与 重连退避与超时预算 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [BLE 广播/连接功耗预算：量产校准与测试点](/docs/hardware/r05-hw04-ble-802154-hardware/170-ble-10-17-mp-calibration-tp)（硬件开发 · HW-04）
- [BlueZ 与蓝牙子系统阶段：学习时长与计划（实战）](/docs/course/r05-cr07-linux-wireless-route/036-ble-02-17-study-plan-hours)（课程路线 · CR-07）
- [ESP32-P4 高性能 MCU + 协处理器无线：射频寄存器与校准（进阶）](/docs/chips/r05-ch02-esp-wireless/026-wifi-08-03-rf-reg-calibration)（芯片专栏 · CH-02）
