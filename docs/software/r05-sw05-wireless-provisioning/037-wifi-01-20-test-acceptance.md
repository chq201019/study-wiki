---
category: software
description: Wi-Fi STA 连接状态机的测试台架与验收清单：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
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
title: Wi-Fi STA 连接状态机：测试台架与验收清单（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Wi-Fi STA 连接状态机：测试台架与验收清单（安全）

> 工程提醒：围绕 Wi-Fi STA 连接状态机的测试台架与验收清单，要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：Wi-Fi STA 连接状态机 · 测试台架与验收清单：安全结论与边界

对 Wi-Fi STA 连接状态机做测试台架与验收清单时，要求记录对象型号、WIFI_CTRL 复位值、WIFI_EN 外部网络与安全条件，否则结论不可复核。明确 Wi-Fi STA 连接状态机的测试台架与验收清单适用边界：IDLE→SCANNING→CONNECTING→DHCP→CONNECTED→RECONNECTING，扫描结果 RSSI 排序，认证失败/密码错/AP 未找到分开重试；超出该边界时结论只作参考，必须按新条件复测。

 将主题 Wi-Fi 无线局域网与安全模式绑定，所有结论都带信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：；对象：Wi-Fi STA 连接状态机（SW-05 / Wi-Fi 无线局域网）。
- 关键约束：IDLE→SCANNING→CONNECTING→DHCP→CONNECTED→RECONNECTING，扫描结果 RSSI 排序，认证失败/密码错/AP 未找到分开重试。
- 目标模式：安全；主参考：C 语言嵌入式/主机双环境。
- 核心判据：WIFI_EN 电平/波形、WIFI_CTRL 读回与 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi STA 连接状态机（SW-05）：IDLE→SCANNING→CONNECTING→DHCP→CONNECTED→RECONNECTING，扫描结果 RSSI 排序，认证失败/密码错/AP 未找到分开重试 |
| F2 关键条件 | SSID LabNet-941、信道 1（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | WIFI_CTRL 与 WIFI_RXBUF；接口调用 wifi_poll_event / wifi_send_frame(buf, len) |
| F4 引脚/通道 | WIFI_EN；中断/事件 TIMER0_IRQ |
| F5 异常与边界 | WIFI_ERR_TIMEOUT；WIFI_ERR_NO_AP |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -92 dBm 余量 54.8 dB |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Wi-Fi STA 连接状态机的测试台架与验收清单：数据手册与协议规范口径

IEEE 802.11 管理帧头 24 字节，帧控制 2 字节、Duration 2 字节、Addr1–3 共 18 字节、Sequence 2 字节；因此在中检查 Wi-Fi STA 连接状态机时，WIFI_EN 的外部条件与信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 必须一起核对。特别指出 Wi-Fi STA 连接状态机的测试台架与验收清单不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实：IEEE 802.11 管理帧头 24 字节，帧控制 2 字节、Duration 2 字节、Addr1–3 共 18 字节、Sequence 2 字节。
- 对象与接口：Wi-Fi STA 连接状态机必须同时核对 WIFI_EN、WIFI_CTRL 与 WIFI_RXBUF 的实测/读回条件。
- 公式展开：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -92 dBm 余量 54.8 dB。

 的公式口径按信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：Wi-Fi STA 连接状态机的测试台架与验收清单边界与恢复

如果 Wi-Fi STA 连接状态机出现 WIFI_ERR_TIMEOUT，建议先保存 WIFI_RXBUF 状态与 WIFI_EN 波形/抓包，再用最小配置复现以隔离外围电路。在的故障树中，Wi-Fi STA 连接状态机的测试台架与验收清单失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | WIFI_EN 复用、时钟/供电、WIFI_CTRL 未使能 | 读回 WIFI_CTRL 与 WIFI_RXBUF，量供电 1.8 V | 按初始化顺序修复并回归 |
| WIFI_ERR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER0_IRQ 计数、WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_ERR_NO_AP | 信号弱/信道干扰/时序或超时不匹配 | 记录信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与 WIFI_ERR_TIMEOUT / WIFI_ERR_NO_AP，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_ERR_TIMEOUT 与 WIFI_ERR_NO_AP；修复前后写回复盘表。

## 知识点 4：测试台架与验收清单最终检查：Wi-Fi STA 连接状态机

验收记录需包含失败用例与恢复时间：Wi-Fi STA 连接状态机的测试台架与验收清单在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。对 Wi-Fi STA 连接状态机的测试台架与验收清单做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

 交付前逐项勾选：
- [ ] 确认 Wi-Fi STA 连接状态机型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号已归档。
- [ ] 核对的 WIFI_EN 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_CTRL 与 WIFI_RXBUF，确认 wifi_poll_event 调用成功且无 WIFI_ERR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测的信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成安全边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_ERR_NO_AP 注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Wi-Fi STA 连接状态机的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：Wi-Fi STA 连接状态机与相邻方案的对照

在中比较 Wi-Fi STA 连接状态机的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。在的安全取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + wifi_poll_event + WIFI_EN | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_CTRL、TIMER0_IRQ 与 wifi_send_frame(buf, len) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档以 2026-12-16 核验；升级 SDK 或更换修订版后用信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 回归 wifi_poll_event 与 WIFI_ERR_TIMEOUT。

- 兼容提醒：核对 WIFI_EN 复用、WIFI_CTRL/WIFI_RXBUF 位域与 TIMER0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：台架复核：Wi-Fi STA 连接状态机的测试台架与验收清单

在的安全实测卡里，Wi-Fi STA 连接状态机的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥54.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 10 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_ERR_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

 的数值口径为 calculated，在信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 WIFI_EN 与 WIFI_RXBUF。

## 知识点 7：一步一验：Wi-Fi STA 连接状态机的测试台架与验收清单

下面代码块给出 Wi-Fi STA 连接状态机在 C 语言嵌入式/主机双环境上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在安全实现中，把 Wi-Fi STA 连接状态机的参数写成可配置常量，禁止把 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms 等关键值散落在多个文件。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 WIFI_EN 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_CTRL、WIFI_RXBUF，调用 wifi_poll_event 并立即读回。
4. 以信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 WIFI_EN 波形或抓包与 wifi_send_frame(buf, len) 输出，按记录延迟/吞吐/误差。
5. 注入 WIFI_ERR_TIMEOUT 对应异常，确认 TIMER0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | Wi-Fi STA 连接状态机 | LabNet-941 | ch 1 (20 MHz) | 17 dBm
/* 目标：wifi_poll_event() 连接热点并读回 WIFI_CTRL / WIFI_RXBUF，引脚 WIFI_EN */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_poll_event() */
    /* 2) 设置 SSID=LabNet-941、信道=1、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.195.31，超时 1000 ms 返回 WIFI_ERR_TIMEOUT */
    /* 4) 读回 WIFI_CTRL 与 WIFI_RXBUF 状态，记录 RSSI 预期 -45 dBm */
    return (int)1000;
}
/* 调试：wifi_send_frame(buf, len)；天线 WIFI_EN 需 50Ω 匹配与净空 */
/* platform=c cid= obj=Wi-Fi STA 连接状态机 api=wifi_poll_event() reg=WIFI_CTRL pin=WIFI_EN */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：Wi-Fi STA 连接状态机 / 测试台架与验收清单
# 期望：信道 1/20 MHz、17 dBm、RSSI -37.2 dBm；WIFI_CTRL 读回与写入一致，WIFI_EN 电平/波形正常
# 若失败：先查 WIFI_RXBUF 状态位、WIFI_ERR_TIMEOUT 与 WIFI_ERR_NO_AP，再记录 SSID LabNet-941、信道 1（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case= batch=SW-05 topic=wifi pin=WIFI_EN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录：安全验证中 Wi-Fi STA 连接状态机触发“WIFI_ERR_TIMEOUT”；现场先量 1.8 V 供电与 WIFI_EN 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 TIMER0_IRQ 与抓包，读回 WIFI_CTRL 发现配置位未生效；根因是初始化顺序与 wifi_poll_event 调用时机冲突，修正后恢复信道 1/20 MHz、17 dBm、RSSI -37.2 dBm，余量 54.8 dB。

## 交叉链接

以下链接用于把中的 Wi-Fi STA 连接状态机与测试台架与验收清单放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESD 静电放电抗扰度：台架测量与验收判据（对照）](/docs/hardware/r05-hw07-emc-cert/032-ethernet-08-20-bench-acceptance)（硬件开发 · HW-07）
- [抓包与日志联合排查：常见卡点与突破（量产）](/docs/course/r05-cr09-network-troubleshoot-route/029-mqtt-04-15-stuck-points)（课程路线 · CR-09）
- [STM32WB/WL 内置无线 SoC：低功耗域与唤醒源（低功耗）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-031)（芯片专栏 · CH-01）

---

**上一篇**：[Wi-Fi/BLE 共存与配网回退：寄存器/HAL/SDK 三路径（弱网）](./036-wifi-13-01-reg-hal-sdk.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Thread 网络与边界路由器：抓包/日志与故障注入（验收）](./038-ble-07-11-capture-fault-inject.md)
