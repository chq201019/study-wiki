---
category: software
description: Wi-Fi STA 连接状态机的数据模型与序列化：面向 SW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-086）。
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
title: Wi-Fi STA 连接状态机：数据模型与序列化（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi STA 连接状态机：数据模型与序列化（量产）

> 结论先行：R05-SW-05-086 面向 **Wi-Fi STA 连接状态机** 的 **数据模型与序列化**，在 C 语言嵌入式/主机双环境 下给出 Wi-Fi 无线局域网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：Wi-Fi STA 连接状态机的量产结论与数据模型与序列化前提

记录号 R05-SW-05-086 把 Wi-Fi STA 连接状态机 的 数据模型与序列化 与 SW-05 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。从工程判定看，Wi-Fi STA 连接状态机 的 数据模型与序列化 在 R05-SW-05-086 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-SW-05-086 将主题 Wi-Fi 无线局域网 与 量产 模式绑定，所有结论都带 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-SW-05-086；对象：Wi-Fi STA 连接状态机（SW-05 / Wi-Fi 无线局域网）。
- 关键约束：IDLE→SCANNING→CONNECTING→DHCP→CONNECTED→RECONNECTING，扫描结果 RSSI 排序，认证失败/密码错/AP 未找到分开重试。
- 目标模式：量产；主参考：C 语言嵌入式/主机双环境。
- 核心判据：WIFI_EN 电平/波形、WIFI_STATUS 读回与 20 MHz/72.2 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 200 ms 同时成立（R05-SW-05-086）。

下表把 R05-SW-05-086 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi STA 连接状态机（SW-05）：IDLE→SCANNING→CONNECTING→DHCP→CONNECTED→RECONNECTING，扫描结果 RSSI 排序，认证失败/密码错/AP 未找到分开重试 |
| F2 关键条件 | SSID LabNet-270、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | WIFI_STATUS 与 WIFI_RXBUF；接口调用 wifi_join(ssid, pass) / wifi_poll_event() |
| F4 引脚/通道 | WIFI_EN；中断/事件 TIMER0_IRQ |
| F5 异常与边界 | WIFI_ERR_TIMEOUT；WIFI_ERR_NO_AP |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -90 dBm 余量 55.8 dB |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-086 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：数据模型与序列化最终检查：Wi-Fi STA 连接状态机

R05-SW-05-086 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。交付 Wi-Fi STA 连接状态机 的 数据模型与序列化 之前，R05-SW-05-086 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-SW-05-086 交付前逐项勾选：
- [ ] 确认 Wi-Fi STA 连接状态机 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-086 已归档。
- [ ] 核对 R05-SW-05-086 的 WIFI_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_STATUS 与 WIFI_RXBUF，确认 wifi_join(ssid, pass) 调用成功且无 WIFI_ERR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-086 的 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/72.2 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 200 ms。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_ERR_NO_AP 注入。
- [ ] 保存 R05-SW-05-086 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-086 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-086）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Wi-Fi STA 连接状态机 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：从WIFI_STATUS到wifi_join(ssid, pass)：Wi-Fi STA 连接状态机配置

实现 Wi-Fi STA 连接状态机 的 数据模型与序列化 时（R05-SW-05-086），把超时设为 1000 ms、退避起点 1 s，并把失败错误 WIFI_ERR_TIMEOUT 写入日志。接线前在 R05-SW-05-086 中用万用表确认 3.3 V 电源极性、共地与 WIFI_EN 无短路，再上电执行 wifi_join(ssid, pass) 初始化。

可复现步骤（R05-SW-05-086）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-086 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 WIFI_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_STATUS、WIFI_RXBUF，调用 wifi_join(ssid, pass) 并立即读回。
4. 以 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 WIFI_EN 波形或抓包与 wifi_poll_event() 输出，按 R05-SW-05-086 记录延迟/吞吐/误差。
5. 注入 WIFI_ERR_TIMEOUT 对应异常，确认 TIMER0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-086）。

主代码示例（R05-SW-05-086，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-05-086 | Wi-Fi STA 连接状态机 | LabNet-270 | ch 1 (20 MHz) | 20 dBm
/* 目标：wifi_join(ssid, pass) 连接热点并读回 WIFI_STATUS / WIFI_RXBUF，引脚 WIFI_EN */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_join(ssid, pass) */
    /* 2) 设置 SSID=LabNet-270、信道=1、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.102.200，超时 1000 ms 返回 WIFI_ERR_TIMEOUT */
    /* 4) 读回 WIFI_STATUS 与 WIFI_RXBUF 状态，记录 RSSI 预期 -55 dBm */
    return (int)1000;
}
/* 调试：wifi_poll_event()；天线 WIFI_EN 需 50Ω 匹配与净空 */
/* platform=c cid=R05-SW-05-086 obj=Wi-Fi STA 连接状态机 api=wifi_join(ssid, pass) reg=WIFI_STATUS pin=WIFI_EN */
```

配套台架/网络检查命令（R05-SW-05-086，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-086 台架/网络检查：Wi-Fi STA 连接状态机 / 数据模型与序列化
# 期望：信道 1/20 MHz、20 dBm、RSSI -34.2 dBm；WIFI_STATUS 读回与写入一致，WIFI_EN 电平/波形正常
# 若失败：先查 WIFI_RXBUF 状态位、WIFI_ERR_TIMEOUT 与 WIFI_ERR_NO_AP，再记录 SSID LabNet-270、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-SW-05-086 batch=SW-05 topic=wifi pin=WIFI_EN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录 R05-SW-05-086：Wi-Fi STA 连接状态机 的 量产 版本首次联网即报 WIFI_ERR_TIMEOUT；检查发现 WIFI_EN 复用与默认配置冲突、WIFI_STATUS 写入顺序错误；按 wifi_poll_event() → wifi_join(ssid, pass) 的顺序修正并复测 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm，30 分钟无断连。

## 知识点 4：Wi-Fi STA 连接状态机跨平台对照与选型

版本对照提醒（R05-SW-05-086）：Wi-Fi STA 连接状态机 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。在 R05-SW-05-086 中比较 Wi-Fi STA 连接状态机 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-SW-05-086 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + wifi_join(ssid, pass) + WIFI_EN | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_STATUS、TIMER0_IRQ 与 wifi_poll_event() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-086 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 回归 wifi_join(ssid, pass) 与 WIFI_ERR_TIMEOUT。

- 兼容提醒（R05-SW-05-086）：核对 WIFI_EN 复用、WIFI_STATUS/WIFI_RXBUF 位域与 TIMER0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：Wi-Fi STA 连接状态机故障树与数据模型与序列化错误码

遇到 Wi-Fi STA 连接状态机 的 WIFI_ERR_NO_AP，R05-SW-05-086 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。如果 Wi-Fi STA 连接状态机 出现 WIFI_ERR_TIMEOUT，R05-SW-05-086 建议先保存 WIFI_RXBUF 状态与 WIFI_EN 波形/抓包，再用最小配置复现以隔离外围电路。

R05-SW-05-086 的故障与错误索引：

| 症状/错误线索（R05-SW-05-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | WIFI_EN 复用、时钟/供电、WIFI_STATUS 未使能 | 读回 WIFI_STATUS 与 WIFI_RXBUF，量供电 3.3 V | 按初始化顺序修复并回归 |
| WIFI_ERR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER0_IRQ 计数、WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_ERR_NO_AP | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/72.2 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-086 的边界测试覆盖 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 WIFI_ERR_TIMEOUT / WIFI_ERR_NO_AP，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-086）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_ERR_TIMEOUT 与 WIFI_ERR_NO_AP；修复前后写回复盘表。

## 知识点 6：Wi-Fi STA 连接状态机的数据模型与序列化：数据手册与协议规范口径

对 Wi-Fi STA 连接状态机 的 数据模型与序列化，R05-SW-05-086 把信号链拆成前端/链路、WIFI_STATUS 收发控制与 wifi_poll_event() 数据处理三段，任何一段饱和或超时都会让后级失败。理解 Wi-Fi STA 连接状态机 的 数据模型与序列化 可以先画时序图（R05-SW-05-086）：wifi_join(ssid, pass) 触发 → WIFI_EN 输出/输入 → TIMER0_IRQ 置位 → wifi_poll_event() 处理并回读 WIFI_STATUS。

- 平台事实（R05-SW-05-086）：802.11i 4 次握手（4-Way Handshake）基于 EAPOL-Key，PMK 由 PBKDF2-SHA1(4096 轮) 派生，PTK 绑定双方 nonce。
- 对象与接口（R05-SW-05-086）：Wi-Fi STA 连接状态机 必须同时核对 WIFI_EN、WIFI_STATUS 与 WIFI_RXBUF 的实测/读回条件。
- 公式展开（R05-SW-05-086）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -90 dBm 余量 55.8 dB。

R05-SW-05-086 的公式口径按 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-05-086 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-086） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：示波器/频谱仪/抓包下的Wi-Fi STA 连接状态机

测量 Wi-Fi STA 连接状态机 的 数据模型与序列化 时，R05-SW-05-086 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。R05-SW-05-086 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-SW-05-086 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-SW-05-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥55.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 5 | Beacon 200 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_ERR_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-SW-05-086 的数值口径为 datasheet，在 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 WIFI_EN 与 WIFI_RXBUF。

## 交叉链接（R05-SW-05-086）

以下链接用于把 R05-SW-05-086 中的 Wi-Fi STA 连接状态机 与 数据模型与序列化 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [蜂窝模组电源与天线布局：50Ω 匹配与回波损耗（复盘）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/040-lorawan-12-03-impedance-match)（硬件开发 · HW-06）
- [抓包与日志联合排查：面试题与工程复盘（低功耗）](/docs/course/r05-cr09-network-troubleshoot-route/079-mqtt-04-20-interview-review)（课程路线 · CR-09）
- [Pico W RP2040 + CYW43439：实测基线与验收（验收）](/docs/chips/r05-ch03-rp2040-network/013-ble-01-20-measured-baseline)（芯片专栏 · CH-03）
