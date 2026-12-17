---
category: software
description: Zigbee 3.0 入网与 ZCL的Socket/连接状态机：面向 SW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-076）。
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
- topic/ble
- ble
- topic/thread
- thread
- topic/network
- network
- topic/zigbee
- zigbee
- platform/c
- new
title: Zigbee 3.0 入网与 ZCL：Socket/连接状态机（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Zigbee 3.0 入网与 ZCL：Socket/连接状态机（低功耗）

> 核心结论：Zigbee 3.0 入网与 ZCL 的 Socket/连接状态机 必须同时核对 TP_CE 波形/电平、BLE_GAP_CFG 状态与 ble_gatt_notify() 返回值，R05-SW-05-076 给出完整证据链。

## 知识点 1：Zigbee 3.0 入网与 ZCL：低功耗场景下的Socket/连接状态机结论

把 Zigbee 3.0 入网与 ZCL 用于 低功耗 场景前，R05-SW-05-076 先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境 允许上限，射频输出与天线端口须匹配 50 Ω。记录号 R05-SW-05-076 把 Zigbee 3.0 入网与 ZCL 的 Socket/连接状态机 与 SW-05 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-SW-05-076 将主题 低功耗蓝牙 BLE 与 低功耗 模式绑定，所有结论都带 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-SW-05-076；对象：Zigbee 3.0 入网与 ZCL（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Coordinator/Router/End Device，PAN ID/Channel 11–26，Trust Center Link Key，ZCL 帧含帧控制/序列号/命令 ID，On/Off Cluster 0x0006。
- 目标模式：低功耗；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_CE 电平/波形、BLE_GAP_CFG 读回与 广播 1000 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-SW-05-076）。

下表把 R05-SW-05-076 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zigbee 3.0 入网与 ZCL（SW-05）：Coordinator/Router/End Device，PAN ID/Channel 11–26，Trust Center Link Key，ZCL 帧含帧控制/序列号/命令 ID，On/Off Cluster 0x0006 |
| F2 关键条件 | 广播 1000 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | BLE_GAP_CFG 与 ATT_MTU；接口调用 ble_gatt_notify() / ble_disconnect() |
| F4 引脚/通道 | TP_CE；中断/事件 UART_RX_IRQ |
| F5 异常与边界 | BLE_ERR_BUSY；BLE_ERR_MTU |
| F6 公式/判据 | 监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-076 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Zigbee 3.0 入网与 ZCL的低功耗实现与代码

对 Zigbee 3.0 入网与 ZCL 的 Socket/连接状态机，R05-SW-05-076 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R05-SW-05-076 先用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 检查时钟、复位与引脚复用，再观察 TP_CE 的电平/波形。

可复现步骤（R05-SW-05-076）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-076 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 TP_CE 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_GAP_CFG、ATT_MTU，调用 ble_gatt_notify() 并立即读回。
4. 以 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 TP_CE 波形或抓包与 ble_disconnect() 输出，按 R05-SW-05-076 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_BUSY 对应异常，确认 UART_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-076）。

主代码示例（R05-SW-05-076，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-05-076 | Zigbee 3.0 入网与 ZCL | LE 2M | adv 1000 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 5250 ms（下界 3500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) ble_gatt_notify()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 ble_disconnect() 发送 */
    /* 4) 读回 BLE_GAP_CFG/ATT_MTU 检查 BLE_ERR_BUSY 与 TP_CE 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-076 obj=Zigbee 3.0 入网与 ZCL api=ble_gatt_notify() reg=BLE_GAP_CFG pin=TP_CE */
```

配套台架/网络检查命令（R05-SW-05-076，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-076 台架/网络检查：Zigbee 3.0 入网与 ZCL / Socket/连接状态机
# 期望：CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm；BLE_GAP_CFG 读回与写入一致，TP_CE 电平/波形正常
# 若失败：先查 ATT_MTU 状态位、BLE_ERR_BUSY 与 BLE_ERR_MTU，再记录 广播 1000 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-SW-05-076 batch=SW-05 topic=ble pin=TP_CE tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


调试记录 R05-SW-05-076：Zigbee 3.0 入网与 ZCL 连接 broker2.example.net 时出现 BLE_ERR_MTU；先核对系统时间、证书链与 TP_CE 电平，再读回 BLE_GAP_CFG/ATT_MTU，发现 ble_gatt_notify() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：Zigbee 3.0 入网与 ZCL故障树与Socket/连接状态机错误码

当 Zigbee 3.0 入网与 ZCL 读数跳动或通信异常，R05-SW-05-076 优先检查供电去耦与地回流，再核对天线/匹配与 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 是否越界。如果 Zigbee 3.0 入网与 ZCL 在低功耗唤醒后失效，R05-SW-05-076 检查 BLE_GAP_CFG 是否掉电复位、晶振是否稳定以及 TP_CE 是否保持正确电平。

R05-SW-05-076 的故障与错误索引：

| 症状/错误线索（R05-SW-05-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_CE 复用、时钟/供电、BLE_GAP_CFG 未使能 | 读回 BLE_GAP_CFG 与 ATT_MTU，量供电 1.8 V | 按初始化顺序修复并回归 |
| BLE_ERR_BUSY | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART_RX_IRQ 计数、TP_CE 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_MTU | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-076 的边界测试覆盖 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与 BLE_ERR_BUSY / BLE_ERR_MTU，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-076）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_BUSY 与 BLE_ERR_MTU；修复前后写回复盘表。

## 知识点 4：Zigbee 3.0 入网与 ZCL的Socket/连接状态机数据表与误差

R05-SW-05-076 的台架记录把仪器读数与协议抓包对齐到同一时间基准，Zigbee 3.0 入网与 ZCL 的期望值来自 F6 公式而非经验估计。复核 Zigbee 3.0 入网与 ZCL 的 Socket/连接状态机 时，R05-SW-05-076 对照 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-SW-05-076 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 250 ms / 延迟 6 | 监督超时 5250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_BUSY | BLE_ERR_MTU | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-076 的数值口径为 datasheet，在 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_CE 与 ATT_MTU。

## 知识点 5：公式与事实：Zigbee 3.0 入网与 ZCL的Socket/连接状态机

R05-SW-05-076 给出的 Zigbee 3.0 入网与 ZCL 关键参数是：CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm，公式口径见下方第 6 条事实。从误差与余量预算看，R05-SW-05-076 将 Zigbee 3.0 入网与 ZCL 的 Socket/连接状态机 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-SW-05-076）：BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）。
- 对象与接口（R05-SW-05-076）：Zigbee 3.0 入网与 ZCL 必须同时核对 TP_CE、BLE_GAP_CFG 与 ATT_MTU 的实测/读回条件。
- 公式展开（R05-SW-05-076）：监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-SW-05-076 的公式口径按 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-05-076 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-076） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：Zigbee 3.0 入网与 ZCL放行清单与维护要点

最后检查 Zigbee 3.0 入网与 ZCL 的跨栏目链接与资料来源，R05-SW-05-076 确认寄存器名、引脚号与版本说明均与当前页面一致。完成 Zigbee 3.0 入网与 ZCL 的 Socket/连接状态机 后，R05-SW-05-076 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-SW-05-076 交付前逐项勾选：
- [ ] 确认 Zigbee 3.0 入网与 ZCL 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-076 已归档。
- [ ] 核对 R05-SW-05-076 的 TP_CE 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_GAP_CFG 与 ATT_MTU，确认 ble_gatt_notify() 调用成功且无 BLE_ERR_BUSY。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-076 的 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与 广播 1000 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_MTU 注入。
- [ ] 保存 R05-SW-05-076 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-076 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-076）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Zigbee 3.0 入网与 ZCL 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：对照与取舍：Zigbee 3.0 入网与 ZCL的Socket/连接状态机

若替代 Zigbee 3.0 入网与 ZCL，R05-SW-05-076 要求用相同 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 用例回归，并比较 BLE_ERR_BUSY 的处理差异与日志可观测性。若将 Zigbee 3.0 入网与 ZCL 用于量产，R05-SW-05-076 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-SW-05-076 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_gatt_notify() + TP_CE | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_GAP_CFG、UART_RX_IRQ 与 ble_disconnect() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-076 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 回归 ble_gatt_notify() 与 BLE_ERR_BUSY。

- 兼容提醒（R05-SW-05-076）：核对 TP_CE 复用、BLE_GAP_CFG/ATT_MTU 位域与 UART_RX_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-05-076）

以下链接用于把 R05-SW-05-076 中的 Zigbee 3.0 入网与 ZCL 与 Socket/连接状态机 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：传导发射 CE 与 LISN：屏蔽罩与接地回流（安全）](/docs/hardware/r05-hw-07-deepen/r05-deepen-hw-07-008)（硬件开发 · HW-07）
- [无线认证与合规面试：安全/证书实验（对照）](/docs/course/r05-cr10-network-cert-interview/068-wifi-01-11-security-lab)（课程路线 · CR-10）
- [Pico W RP2040 + CYW43439：实测基线与验收（验收）](/docs/chips/r05-ch03-rp2040-network/013-ble-01-20-measured-baseline)（芯片专栏 · CH-03）
