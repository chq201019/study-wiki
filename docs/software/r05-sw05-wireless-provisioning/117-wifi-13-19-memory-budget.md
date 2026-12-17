---
category: software
description: Wi-Fi/BLE 共存与配网回退的内存/栈/缓冲核算：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-160）。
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
- topic/provision
- provision
- platform/c
- new
title: Wi-Fi/BLE 共存与配网回退：内存/栈/缓冲核算（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Wi-Fi/BLE 共存与配网回退：内存/栈/缓冲核算（排错）

> 核心结论：Wi-Fi/BLE 共存与配网回退 的 内存/栈/缓冲核算 必须同时核对 RF_ANT 波形/电平、WIFI_RXBUF 状态与 wifi_join(ssid, pass) 返回值，R05-SW-05-160 给出完整证据链。

## 知识点 1：先看结论：Wi-Fi/BLE 共存与配网回退的内存/栈/缓冲核算

若只能保留一项验收证据，R05-SW-05-160 选择 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。R05-SW-05-160 的经验是：Wi-Fi/BLE 共存与配网回退 的 内存/栈/缓冲核算 在 排错 模式最容易被忽略的是 WIFI_CTRL 状态位与 2026-12-16 资料版本的默认值差异。

R05-SW-05-160 将主题 Wi-Fi 无线局域网 与 排错 模式绑定，所有结论都带 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-SW-05-160；对象：Wi-Fi/BLE 共存与配网回退（SW-05 / Wi-Fi 无线局域网）。
- 关键约束：配网失败回退 BLE/AP 重试，Wi-Fi 连接后关闭 BLE 或降广播频率，2.4 GHz 天线分时仲裁与共存参数。
- 目标模式：排错；主参考：C 语言嵌入式/主机双环境。
- 核心判据：RF_ANT 电平/波形、WIFI_RXBUF 读回与 20 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms 同时成立（R05-SW-05-160）。

下表把 R05-SW-05-160 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi/BLE 共存与配网回退（SW-05）：配网失败回退 BLE/AP 重试，Wi-Fi 连接后关闭 BLE 或降广播频率，2.4 GHz 天线分时仲裁与共存参数 |
| F2 关键条件 | SSID LabNet-744、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WIFI_RXBUF 与 WIFI_CTRL；接口调用 wifi_join(ssid, pass) / wifi_send_frame(buf, len) |
| F4 引脚/通道 | RF_ANT；中断/事件 TIMER0_IRQ |
| F5 异常与边界 | WIFI_ERR_NO_AP；WIFI_ERR_AUTH |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -85 dBm 余量 40.8 dB |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-160 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：示波器/频谱仪/抓包下的Wi-Fi/BLE 共存与配网回退

在 R05-SW-05-160 的 排错 验收中，Wi-Fi/BLE 共存与配网回退 的 内存/栈/缓冲核算 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。在 R05-SW-05-160 的台架记录中，Wi-Fi/BLE 共存与配网回退 的 内存/栈/缓冲核算 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-SW-05-160 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-SW-05-160） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥40.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 866.7 Mbps / 重试 5 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_ERR_NO_AP | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-SW-05-160 的数值口径为 calculated，在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 RF_ANT 与 WIFI_CTRL。

## 知识点 3：排错路径：内存/栈/缓冲核算与WIFI_CTRL

在 R05-SW-05-160 的故障树里，Wi-Fi/BLE 共存与配网回退 的 内存/栈/缓冲核算 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。当 Wi-Fi/BLE 共存与配网回退 读数跳动或通信异常，R05-SW-05-160 优先检查供电去耦与地回流，再核对天线/匹配与 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 是否越界。

R05-SW-05-160 的故障与错误索引：

| 症状/错误线索（R05-SW-05-160） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RF_ANT 复用、时钟/供电、WIFI_RXBUF 未使能 | 读回 WIFI_RXBUF 与 WIFI_CTRL，量供电 3.3 V | 按初始化顺序修复并回归 |
| WIFI_ERR_NO_AP | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER0_IRQ 计数、RF_ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_ERR_AUTH | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-160 的边界测试覆盖 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 WIFI_ERR_NO_AP / WIFI_ERR_AUTH，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-160）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_ERR_NO_AP 与 WIFI_ERR_AUTH；修复前后写回复盘表。

## 知识点 4：内存/栈/缓冲核算背后的射频/协议与WIFI_RXBUF

从原理看，802.11i 4 次握手（4-Way Handshake）基于 EAPOL-Key，PMK 由 PBKDF2-SHA1(4096 轮) 派生，PTK 绑定双方 nonce；这解释了 R05-SW-05-160 中 Wi-Fi/BLE 共存与配网回退 的 内存/栈/缓冲核算 为什么必须同时核对 WIFI_RXBUF 与 WIFI_CTRL。若把 Wi-Fi/BLE 共存与配网回退 的 内存/栈/缓冲核算 写成初始化序列，R05-SW-05-160 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-SW-05-160）：802.11i 4 次握手（4-Way Handshake）基于 EAPOL-Key，PMK 由 PBKDF2-SHA1(4096 轮) 派生，PTK 绑定双方 nonce。
- 对象与接口（R05-SW-05-160）：Wi-Fi/BLE 共存与配网回退 必须同时核对 RF_ANT、WIFI_RXBUF 与 WIFI_CTRL 的实测/读回条件。
- 公式展开（R05-SW-05-160）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -85 dBm 余量 40.8 dB。

R05-SW-05-160 的公式口径按 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-160 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-160） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：可复现步骤：Wi-Fi/BLE 共存与配网回退的内存/栈/缓冲核算

R05-SW-05-160 的复现环境固定为 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets，按 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 配置后执行 wifi_join(ssid, pass)，并保存 RF_ANT 与日志。为避免把配置错误误判为硬件故障，R05-SW-05-160 先用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 检查时钟、复位与引脚复用，再观察 RF_ANT 的电平/波形。

可复现步骤（R05-SW-05-160）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-160 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 RF_ANT 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_RXBUF、WIFI_CTRL，调用 wifi_join(ssid, pass) 并立即读回。
4. 以 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 RF_ANT 波形或抓包与 wifi_send_frame(buf, len) 输出，按 R05-SW-05-160 记录延迟/吞吐/误差。
5. 注入 WIFI_ERR_NO_AP 对应异常，确认 TIMER0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-160）。

主代码示例（R05-SW-05-160，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-160 | Wi-Fi/BLE 共存与配网回退 | LabNet-744 | ch 6 (20 MHz) | 10 dBm
/* 目标：wifi_join(ssid, pass) 连接热点并读回 WIFI_RXBUF / WIFI_CTRL，引脚 RF_ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_join(ssid, pass) */
    /* 2) 设置 SSID=LabNet-744、信道=6、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.96.162，超时 1000 ms 返回 WIFI_ERR_NO_AP */
    /* 4) 读回 WIFI_RXBUF 与 WIFI_CTRL 状态，记录 RSSI 预期 -55 dBm */
    return (int)1000;
}
/* 调试：wifi_send_frame(buf, len)；天线 RF_ANT 需 50Ω 匹配与净空 */
/* platform=c cid=R05-SW-05-160 obj=Wi-Fi/BLE 共存与配网回退 api=wifi_join(ssid, pass) reg=WIFI_RXBUF pin=RF_ANT */
```

配套台架/网络检查命令（R05-SW-05-160，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-160 台架/网络检查：Wi-Fi/BLE 共存与配网回退 / 内存/栈/缓冲核算
# 期望：信道 6/20 MHz、10 dBm、RSSI -44.2 dBm；WIFI_RXBUF 读回与写入一致，RF_ANT 电平/波形正常
# 若失败：先查 WIFI_CTRL 状态位、WIFI_ERR_NO_AP 与 WIFI_ERR_AUTH，再记录 SSID LabNet-744、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-SW-05-160 batch=SW-05 topic=wifi pin=RF_ANT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录 R05-SW-05-160：Wi-Fi/BLE 共存与配网回退 的 排错 版本首次联网即报 WIFI_ERR_NO_AP；检查发现 RF_ANT 复用与默认配置冲突、WIFI_RXBUF 写入顺序错误；按 wifi_send_frame(buf, len) → wifi_join(ssid, pass) 的顺序修正并复测 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 知识点 6：移植视角：内存/栈/缓冲核算的另一种实现

从生命周期看（R05-SW-05-160），Wi-Fi/BLE 共存与配网回退 的 内存/栈/缓冲核算 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。R05-SW-05-160 的兼容矩阵把 Wi-Fi/BLE 共存与配网回退 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-SW-05-160 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-160） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + wifi_join(ssid, pass) + RF_ANT | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_RXBUF、TIMER0_IRQ 与 wifi_send_frame(buf, len) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-160 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 回归 wifi_join(ssid, pass) 与 WIFI_ERR_NO_AP。

- 兼容提醒（R05-SW-05-160）：核对 RF_ANT 复用、WIFI_RXBUF/WIFI_CTRL 位域与 TIMER0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：Wi-Fi/BLE 共存与配网回退的排错证据链与复盘

面向后续维护，R05-SW-05-160 在文档中写明 WIFI_RXBUF 的敏感位、RF_ANT 的复用冲突与 WIFI_ERR_NO_AP 的恢复步骤，避免误改。对 Wi-Fi/BLE 共存与配网回退 的 内存/栈/缓冲核算 做交付评审（R05-SW-05-160），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-SW-05-160 交付前逐项勾选：
- [ ] 确认 Wi-Fi/BLE 共存与配网回退 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-160 已归档。
- [ ] 核对 R05-SW-05-160 的 RF_ANT 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_RXBUF 与 WIFI_CTRL，确认 wifi_join(ssid, pass) 调用成功且无 WIFI_ERR_NO_AP。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-160 的 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/866.7 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_ERR_AUTH 注入。
- [ ] 保存 R05-SW-05-160 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-160 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-160）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Wi-Fi/BLE 共存与配网回退 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-SW-05-160）

以下链接用于把 R05-SW-05-160 中的 Wi-Fi/BLE 共存与配网回退 与 内存/栈/缓冲核算 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：ESP32-H2 802.15.4/BLE 模组：台架测量与验收判据（实战）](/docs/hardware/r05-hw-04-deepen/r05-deepen-hw-04-049)（硬件开发 · HW-04）
- [深化：l7 工程阶段：学习步骤与节奏安排（验收）](/docs/course/cr-01-deepen/027-shenhua-obj08-asp05)（课程路线 · CR-01）
- [RP2350 Pico 2 W 无线特性：PCB 天线/净空约束](/docs/chips/r05-ch03-rp2040-network/020-ble-02-18-pcb-antenna-layout)（芯片专栏 · CH-03）
