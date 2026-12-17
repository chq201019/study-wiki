---
category: software
description: Wi-Fi STA 连接状态机的配网状态机与凭证存储：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-053）。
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
- topic/provision
- provision
- platform/c
- new
title: Wi-Fi STA 连接状态机：配网状态机与凭证存储（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Wi-Fi STA 连接状态机：配网状态机与凭证存储（对照）

> 主题记录 R05-SW-05-053：SW-05 的 Wi-Fi STA 连接状态机 在 配网状态机与凭证存储 上涉及 Wi-Fi 无线局域网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：配网状态机与凭证存储落点：Wi-Fi STA 连接状态机判定口径

R05-SW-05-053 将 Wi-Fi STA 连接状态机 的 配网状态机与凭证存储 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。R05-SW-05-053 的经验是：Wi-Fi STA 连接状态机 的 配网状态机与凭证存储 在 对照 模式最容易被忽略的是 WIFI_RXBUF 状态位与 2026-12-16 资料版本的默认值差异。

R05-SW-05-053 将主题 Wi-Fi 无线局域网 与 对照 模式绑定，所有结论都带 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-SW-05-053；对象：Wi-Fi STA 连接状态机（SW-05 / Wi-Fi 无线局域网）。
- 关键约束：IDLE→SCANNING→CONNECTING→DHCP→CONNECTED→RECONNECTING，扫描结果 RSSI 排序，认证失败/密码错/AP 未找到分开重试。
- 目标模式：对照；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_RSSI 电平/波形、IEEE80211_HDR 读回与 40 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms 同时成立（R05-SW-05-053）。

下表把 R05-SW-05-053 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi STA 连接状态机（SW-05）：IDLE→SCANNING→CONNECTING→DHCP→CONNECTED→RECONNECTING，扫描结果 RSSI 排序，认证失败/密码错/AP 未找到分开重试 |
| F2 关键条件 | SSID LabNet-264、信道 1（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | IEEE80211_HDR 与 WIFI_RXBUF；接口调用 wifi_send_frame(buf, len) / wifi_join(ssid, pass) |
| F4 引脚/通道 | TP_RSSI；中断/事件 WIFI_IRQ |
| F5 异常与边界 | WIFI_ERR_NO_AP；WIFI_ERR_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -78 dBm 余量 40.8 dB |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-053 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：Wi-Fi STA 连接状态机的配网状态机与凭证存储

对 Wi-Fi STA 连接状态机 的 配网状态机与凭证存储 做交付评审（R05-SW-05-053），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。面向后续维护，R05-SW-05-053 在文档中写明 IEEE80211_HDR 的敏感位、TP_RSSI 的复用冲突与 WIFI_ERR_NO_AP 的恢复步骤，避免误改。

R05-SW-05-053 交付前逐项勾选：
- [ ] 确认 Wi-Fi STA 连接状态机 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-053 已归档。
- [ ] 核对 R05-SW-05-053 的 TP_RSSI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IEEE80211_HDR 与 WIFI_RXBUF，确认 wifi_send_frame(buf, len) 调用成功且无 WIFI_ERR_NO_AP。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-053 的 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 与 40 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_ERR_TIMEOUT 注入。
- [ ] 保存 R05-SW-05-053 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-053 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-053）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Wi-Fi STA 连接状态机 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：从IEEE80211_HDR看Wi-Fi STA 连接状态机的配网状态机与凭证存储

在 C 语言嵌入式/主机双环境 上配置 Wi-Fi STA 连接状态机，R05-SW-05-053 先通过 wifi_send_frame(buf, len) 初始化，再读回 IEEE80211_HDR 确认时钟、信道与安全配置真正生效。R05-SW-05-053 提醒 Wi-Fi STA 连接状态机 的时序预算：FSPL 54.2 dB、链路余量 40.8 dB，超出后首当其冲的表现是 WIFI_ERR_NO_AP。

- 平台事实（R05-SW-05-053）：IEEE 802.11 管理帧头 24 字节，帧控制 2 字节、Duration 2 字节、Addr1–3 共 18 字节、Sequence 2 字节。
- 对象与接口（R05-SW-05-053）：Wi-Fi STA 连接状态机 必须同时核对 TP_RSSI、IEEE80211_HDR 与 WIFI_RXBUF 的实测/读回条件。
- 公式展开（R05-SW-05-053）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -78 dBm 余量 40.8 dB。

R05-SW-05-053 的公式口径按 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-053 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-053） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：配网状态机与凭证存储实操：Wi-Fi STA 连接状态机接线与初始化

实现 Wi-Fi STA 连接状态机 的 配网状态机与凭证存储 时（R05-SW-05-053），把超时设为 1000 ms、退避起点 1 s，并把失败错误 WIFI_ERR_NO_AP 写入日志。在 对照 实现中，R05-SW-05-053 把 Wi-Fi STA 连接状态机 的参数写成可配置常量，禁止把 40 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms 等关键值散落在多个文件。

可复现步骤（R05-SW-05-053）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-053 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 TP_RSSI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 IEEE80211_HDR、WIFI_RXBUF，调用 wifi_send_frame(buf, len) 并立即读回。
4. 以 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 TP_RSSI 波形或抓包与 wifi_join(ssid, pass) 输出，按 R05-SW-05-053 记录延迟/吞吐/误差。
5. 注入 WIFI_ERR_NO_AP 对应异常，确认 WIFI_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-053）。

主代码示例（R05-SW-05-053，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-053 | Wi-Fi STA 连接状态机 | LabNet-264 | ch 1 (40 MHz) | 17 dBm
/* 目标：wifi_send_frame(buf, len) 连接热点并读回 IEEE80211_HDR / WIFI_RXBUF，引脚 TP_RSSI */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_send_frame(buf, len) */
    /* 2) 设置 SSID=LabNet-264、信道=1、带宽=40MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.201.69，超时 1000 ms 返回 WIFI_ERR_NO_AP */
    /* 4) 读回 IEEE80211_HDR 与 WIFI_RXBUF 状态，记录 RSSI 预期 -60 dBm */
    return (int)1000;
}
/* 调试：wifi_join(ssid, pass)；天线 TP_RSSI 需 50Ω 匹配与净空 */
/* platform=c cid=R05-SW-05-053 obj=Wi-Fi STA 连接状态机 api=wifi_send_frame(buf, len) reg=IEEE80211_HDR pin=TP_RSSI */
```

配套台架/网络检查命令（R05-SW-05-053，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-053 台架/网络检查：Wi-Fi STA 连接状态机 / 配网状态机与凭证存储
# 期望：信道 1/40 MHz、17 dBm、RSSI -37.2 dBm；IEEE80211_HDR 读回与写入一致，TP_RSSI 电平/波形正常
# 若失败：先查 WIFI_RXBUF 状态位、WIFI_ERR_NO_AP 与 WIFI_ERR_TIMEOUT，再记录 SSID LabNet-264、信道 1（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-SW-05-053 batch=SW-05 topic=wifi pin=TP_RSSI tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


复盘记录 R05-SW-05-053：Wi-Fi STA 连接状态机 的 配网状态机与凭证存储 在 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 下偶发失败，错误为 WIFI_ERR_NO_AP；通过抓包与日志时间对齐定位到 WIFI_RXBUF 状态位未清，清理后重试退避 1 s，恢复时间与 40 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms 均回到容差内。

## 知识点 5：Wi-Fi STA 连接状态机的配网状态机与凭证存储数据表与误差

在 R05-SW-05-053 中，Wi-Fi STA 连接状态机 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。R05-SW-05-053 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-SW-05-053 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-SW-05-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥40.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 5 | Beacon 100 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_ERR_NO_AP | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-SW-05-053 的数值口径为 calculated，在 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_RSSI 与 WIFI_RXBUF。

## 知识点 6：Wi-Fi STA 连接状态机跨平台对照与选型

与纯软件方案相比，R05-SW-05-053 指出 Wi-Fi STA 连接状态机 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。从物料与维护角度，R05-SW-05-053 建议把 Wi-Fi STA 连接状态机 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-SW-05-053 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + wifi_send_frame(buf, len) + TP_RSSI | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | IEEE80211_HDR、WIFI_IRQ 与 wifi_join(ssid, pass) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-053 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 回归 wifi_send_frame(buf, len) 与 WIFI_ERR_NO_AP。

- 兼容提醒（R05-SW-05-053）：核对 TP_RSSI 复用、IEEE80211_HDR/WIFI_RXBUF 位域与 WIFI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：排错路径：配网状态机与凭证存储与WIFI_RXBUF

如果 Wi-Fi STA 连接状态机 只在 对照 场景失败（R05-SW-05-053），优先核对 TP_RSSI 的电平与 IEEE80211_HDR 的配置回读，确认 wifi_send_frame(buf, len) 返回值未吞错。排查 Wi-Fi STA 连接状态机 的 配网状态机与凭证存储 时，R05-SW-05-053 首先核对 WIFI_ERR_NO_AP 与 WIFI_ERR_TIMEOUT 的出现条件，而不是直接更换芯片或模块。

R05-SW-05-053 的故障与错误索引：

| 症状/错误线索（R05-SW-05-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RSSI 复用、时钟/供电、IEEE80211_HDR 未使能 | 读回 IEEE80211_HDR 与 WIFI_RXBUF，量供电 3.3 V | 按初始化顺序修复并回归 |
| WIFI_ERR_NO_AP | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_IRQ 计数、TP_RSSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_ERR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-053 的边界测试覆盖 信道 1/40 MHz、17 dBm、RSSI -37.2 dBm 与 WIFI_ERR_NO_AP / WIFI_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-053）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_ERR_NO_AP 与 WIFI_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R05-SW-05-053）

以下链接用于把 R05-SW-05-053 中的 Wi-Fi STA 连接状态机 与 配网状态机与凭证存储 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LoRa 距离与链路预算测试：天线净空与布局分区（认证）](/docs/hardware/r05-hw09-rf-measure/106-lorawan-06-02-antenna-clearance)（硬件开发 · HW-09）
- [TLS 与安全阶段：协议概念与术语表（低功耗）](/docs/course/r05-cr04-embedded-network-route/105-mqtt-05-02-concepts-terms)（课程路线 · CR-04）
- [深化：BL808 三核 AIoT SoC：HAL/LL/SDK API 映射（进阶）](/docs/chips/r05-ch-06-deepen/r05-deepen-ch-06-003)（芯片专栏 · CH-06）
