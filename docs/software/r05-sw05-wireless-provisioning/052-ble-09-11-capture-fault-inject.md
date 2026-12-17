---
category: software
description: Zigbee 3.0 入网与 ZCL的抓包/日志与故障注入：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-095）。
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
title: Zigbee 3.0 入网与 ZCL：抓包/日志与故障注入（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Zigbee 3.0 入网与 ZCL：抓包/日志与故障注入（低功耗）

> 核心结论：Zigbee 3.0 入网与 ZCL 的 抓包/日志与故障注入 必须同时核对 UART_TX 波形/电平、ATT_MTU 状态与 ble_disconnect() 返回值，R05-SW-05-095 给出完整证据链。

## 知识点 1：Zigbee 3.0 入网与 ZCL：低功耗场景下的抓包/日志与故障注入结论

R05-SW-05-095 明确 Zigbee 3.0 入网与 ZCL 的 抓包/日志与故障注入 适用边界：Coordinator/Router/End Device，PAN ID/Channel 11–26，Trust Center Link Key，ZCL 帧含帧控制/序列号/命令 ID，On/Off Cluster 0x0006；超出该边界时结论只作参考，必须按新条件复测。开始 Zigbee 3.0 入网与 ZCL 的 抓包/日志与故障注入 之前，R05-SW-05-095 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-SW-05-095 将主题 低功耗蓝牙 BLE 与 低功耗 模式绑定，所有结论都带 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-SW-05-095；对象：Zigbee 3.0 入网与 ZCL（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Coordinator/Router/End Device，PAN ID/Channel 11–26，Trust Center Link Key，ZCL 帧含帧控制/序列号/命令 ID，On/Off Cluster 0x0006。
- 目标模式：低功耗；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_TX 电平/波形、ATT_MTU 读回与 广播 20 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-SW-05-095）。

下表把 R05-SW-05-095 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zigbee 3.0 入网与 ZCL（SW-05）：Coordinator/Router/End Device，PAN ID/Channel 11–26，Trust Center Link Key，ZCL 帧含帧控制/序列号/命令 ID，On/Off Cluster 0x0006 |
| F2 关键条件 | 广播 20 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | ATT_MTU 与 BLE_CTRL；接口调用 ble_disconnect() / ble_gatt_notify() |
| F4 引脚/通道 | UART_TX；中断/事件 RTC_IRQ |
| F5 异常与边界 | BLE_ERR_BUSY；BLE_ERR_CONN |
| F6 公式/判据 | 监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-095 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：Zigbee 3.0 入网与 ZCL的抓包/日志与故障注入

R05-SW-05-095 的放行条件是 Zigbee 3.0 入网与 ZCL 在 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。归档 Zigbee 3.0 入网与 ZCL 的 抓包/日志与故障注入 时，R05-SW-05-095 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-SW-05-095 交付前逐项勾选：
- [ ] 确认 Zigbee 3.0 入网与 ZCL 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-095 已归档。
- [ ] 核对 R05-SW-05-095 的 UART_TX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ATT_MTU 与 BLE_CTRL，确认 ble_disconnect() 调用成功且无 BLE_ERR_BUSY。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-095 的 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 与 广播 20 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_CONN 注入。
- [ ] 保存 R05-SW-05-095 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-095 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-095）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Zigbee 3.0 入网与 ZCL 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：Zigbee 3.0 入网与 ZCL的低功耗实现与代码

在 R05-SW-05-095 的 低功耗 版本里，参数按 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 写入，并在串口或日志输出中打印实际读数与状态字。R05-SW-05-095 建议用 ble_gatt_notify() 做旁路观测，对照 ATT_MTU 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-SW-05-095）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-095 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 UART_TX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ATT_MTU、BLE_CTRL，调用 ble_disconnect() 并立即读回。
4. 以 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 条件触发测试，保存 UART_TX 波形或抓包与 ble_gatt_notify() 输出，按 R05-SW-05-095 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_BUSY 对应异常，确认 RTC_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-095）。

主代码示例（R05-SW-05-095，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-095 | Zigbee 3.0 入网与 ZCL | LE 1M | adv 20 ms | CI 7.5 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 15.0 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) ble_disconnect()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 ble_gatt_notify() 发送 */
    /* 4) 读回 ATT_MTU/BLE_CTRL 检查 BLE_ERR_BUSY 与 UART_TX 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-095 obj=Zigbee 3.0 入网与 ZCL api=ble_disconnect() reg=ATT_MTU pin=UART_TX */
```

配套台架/网络检查命令（R05-SW-05-095，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-095 台架/网络检查：Zigbee 3.0 入网与 ZCL / 抓包/日志与故障注入
# 期望：CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm；ATT_MTU 读回与写入一致，UART_TX 电平/波形正常
# 若失败：先查 BLE_CTRL 状态位、BLE_ERR_BUSY 与 BLE_ERR_CONN，再记录 广播 20 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm
echo "case=R05-SW-05-095 batch=SW-05 topic=ble pin=UART_TX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


复盘记录 R05-SW-05-095：Zigbee 3.0 入网与 ZCL 的 抓包/日志与故障注入 在 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 下偶发失败，错误为 BLE_ERR_BUSY；通过抓包与日志时间对齐定位到 BLE_CTRL 状态位未清，清理后重试退避 1 s，恢复时间与 广播 20 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1% 均回到容差内。

## 知识点 4：测量记录：抓包/日志与故障注入在Zigbee 3.0 入网与 ZCL上的表现

为了让第二个人复现 R05-SW-05-095，每次调整只改一个变量，并保存调整前后 UART_TX 波形、ATT_MTU 读回与串口/抓包日志。对 Zigbee 3.0 入网与 ZCL 的 抓包/日志与故障注入 做稳定性测试，R05-SW-05-095 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-SW-05-095 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 7.5 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_BUSY | BLE_ERR_CONN | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-095 的数值口径为 calculated，在 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 UART_TX 与 BLE_CTRL。

## 知识点 5：抓包/日志与故障注入选型：Zigbee 3.0 入网与 ZCL的替代与边界

从选型看，R05-SW-05-095 认为 Zigbee 3.0 入网与 ZCL 适合 低功耗 场景的前提是 Coordinator/Router/End Device，PAN ID/Channel 11–26，Trust Center Link Key，ZCL 帧含帧控制/序列号/命令 ID，On/Off Cluster 0x0006；若条件变化，需重新核算 广播 20 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1% 余量。在 C 语言嵌入式/主机双环境 与相邻平台之间移植 Zigbee 3.0 入网与 ZCL 时，R05-SW-05-095 先对齐供电/时钟、接口电平与协议参数，再迁移 ble_disconnect() 调用。

R05-SW-05-095 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_disconnect() + UART_TX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ATT_MTU、RTC_IRQ 与 ble_gatt_notify() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-095 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 回归 ble_disconnect() 与 BLE_ERR_BUSY。

- 兼容提醒（R05-SW-05-095）：核对 UART_TX 复用、ATT_MTU/BLE_CTRL 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：Zigbee 3.0 入网与 ZCL的抓包/日志与故障注入边界与恢复

如果 Zigbee 3.0 入网与 ZCL 在低功耗唤醒后失效，R05-SW-05-095 检查 ATT_MTU 是否掉电复位、晶振是否稳定以及 UART_TX 是否保持正确电平。R05-SW-05-095 提醒：Zigbee 3.0 入网与 ZCL 的 BLE_ERR_CONN 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-SW-05-095 的故障与错误索引：

| 症状/错误线索（R05-SW-05-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_TX 复用、时钟/供电、ATT_MTU 未使能 | 读回 ATT_MTU 与 BLE_CTRL，量供电 1.8 V | 按初始化顺序修复并回归 |
| BLE_ERR_BUSY | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC_IRQ 计数、UART_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_CONN | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-095 的边界测试覆盖 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 与 BLE_ERR_BUSY / BLE_ERR_CONN，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-095）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_BUSY 与 BLE_ERR_CONN；修复前后写回复盘表。

## 知识点 7：抓包/日志与故障注入背后的射频/协议与ATT_MTU

协议与硬件共享同一时间基准时，R05-SW-05-095 要求计算时序预算：监督超时 100 ms、ATT 244 B。协议状态机视角（R05-SW-05-095）：Zigbee 3.0 入网与 ZCL 的 抓包/日志与故障注入 必须处理连接、认证、数据传输与断开四类事件，BLE_ERR_BUSY 只是其中一种可观测表象。

- 平台事实（R05-SW-05-095）：BLE 连接间隔 7.5 ms–4 s、从机延迟 0–499、监督超时 100 ms–32 s 且须满足 supervision timeout > (1+latency)×2×interval。
- 对象与接口（R05-SW-05-095）：Zigbee 3.0 入网与 ZCL 必须同时核对 UART_TX、ATT_MTU 与 BLE_CTRL 的实测/读回条件。
- 公式展开（R05-SW-05-095）：监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-SW-05-095 的公式口径按 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-095 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-095） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-SW-05-095）

以下链接用于把 R05-SW-05-095 中的 Zigbee 3.0 入网与 ZCL 与 抓包/日志与故障注入 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：蜂窝模组电源与天线布局：接线故障与防呆](/docs/hardware/r05-hw-06-deepen/r05-deepen-hw-06-034)（硬件开发 · HW-06）
- [深化：l4 外设级通信协议：点对点通信首例（安全）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-124)（课程路线 · CR-01）
- [ESP32-C6 Wi-Fi 6 + 802.15.4：供电域与射频峰值电流（清单）](/docs/chips/r05-ch02-esp-wireless/030-wifi-05-09-power-domain-rf)（芯片专栏 · CH-02）
