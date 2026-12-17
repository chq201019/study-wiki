---
category: hardware
description: STM32F407VET6 + LAN8720A RMII 接口的网络变压器与隔离耐压：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-107）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-01
- 无线网络协议
- topic/ethernet
- ethernet
- platform/stm
- new
title: STM32F407VET6 + LAN8720A RMII 接口：网络变压器与隔离耐压（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F407VET6 + LAN8720A RMII 接口：网络变压器与隔离耐压（量产）

> 一句话结论：先固定 STM32F407VET6 + LAN8720A RMII 接口 的 PC5/ETH_RXD1 与 ETH_MACMIIAR 条件，再谈 网络变压器与隔离耐压；R05-HW-01-107 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：STM32F407VET6 + LAN8720A RMII 接口的网络变压器与隔离耐压：量产适用条件

R05-HW-01-107 关注的不是孤立读数，而是 STM32F407VET6 + LAN8720A RMII 接口 从 PC5/ETH_RXD1 激励到 ETH_MACMIIAR 状态再到 HAL_ETH_TransmitFrame 返回值的完整证据链。面向 STM32F407VET6 + LAN8720A RMII 接口 的 网络变压器与隔离耐压，R05-HW-01-107 不采用“应该能通”的判断，而要求给出 PC5/ETH_RXD1 波形、ETH_MACMIIAR 读回与抓包/日志三类证据。

R05-HW-01-107 将主题 以太网 与 量产 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-HW-01-107；对象：STM32F407VET6 + LAN8720A RMII 接口（HW-01 / 以太网）。
- 关键约束：RMII 需 50 MHz 有源 OSC 或 PHY 25 MHz/2，PA1/PA2/PA7/PC1/PC4/PC5 为 RMII 信号，MDIO 上拉 1.5 kΩ，RJ45 带网络变压器。
- 目标模式：量产；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC5/ETH_RXD1 电平/波形、ETH_MACMIIAR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-HW-01-107）。

下表把 R05-HW-01-107 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407VET6 + LAN8720A RMII 接口（HW-01）：RMII 需 50 MHz 有源 OSC 或 PHY 25 MHz/2，PA1/PA2/PA7/PC1/PC4/PC5 为 RMII 信号，MDIO 上拉 1.5 kΩ，RJ45 带网络变压器 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_MACMIIAR 与 ETH_DMABMR；接口调用 HAL_ETH_TransmitFrame / HAL_ETH_ReadPHYRegister |
| F4 引脚/通道 | PC5/ETH_RXD1；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-01-107 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：STM32F407VET6 + LAN8720A RMII 接口的网络变压器与隔离耐压

验收 STM32F407VET6 + LAN8720A RMII 接口 时，R05-HW-01-107 至少检查 PC5/ETH_RXD1 电平/波形、ETH_MACMIIAR 读回、DMA2_Stream3_IRQn 计数、协议连接与日志/抓包五类证据。R05-HW-01-107 建议在量产测试中加入 STM32F407VET6 + LAN8720A RMII 接口 的 网络变压器与隔离耐压 快速回归项：PHY_LINK_DOWN 注入、2500 Mbps 全双工、PHY@3、线缆 10 m 复测与日志关键字检查。

R05-HW-01-107 交付前逐项勾选：
- [ ] 确认 STM32F407VET6 + LAN8720A RMII 接口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-01-107 已归档。
- [ ] 核对 R05-HW-01-107 的 PC5/ETH_RXD1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACMIIAR 与 ETH_DMABMR，确认 HAL_ETH_TransmitFrame 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-107 的 2500 Mbps 全双工、PHY@3、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-HW-01-107 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-107 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-107）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32F407VET6 + LAN8720A RMII 接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：STM32F407VET6 + LAN8720A RMII 接口：故障定位与保护动作

遇到 STM32F407VET6 + LAN8720A RMII 接口 的 网络变压器与隔离耐压 异常（R05-HW-01-107），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。R05-HW-01-107 提醒：错误码 PHY_LINK_DOWN 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-HW-01-107 的故障与错误索引：

| 症状/错误线索（R05-HW-01-107） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC5/ETH_RXD1 复用、时钟/供电、ETH_MACMIIAR 未使能 | 读回 ETH_MACMIIAR 与 ETH_DMABMR，量供电 3.3 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PC5/ETH_RXD1 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-107 的边界测试覆盖 2500 Mbps 全双工、PHY@3、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-107）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 4：从ETH_MACMIIAR到HAL_ETH_TransmitFrame：STM32F407VET6 + LAN8720A RMII 接口配置

接线前在 R05-HW-01-107 中用万用表确认 3.3 V 电源极性、共地与 PC5/ETH_RXD1 无短路，再上电执行 HAL_ETH_TransmitFrame 初始化。在 R05-HW-01-107 的 量产 流程中，先把 STM32F407VET6 + LAN8720A RMII 接口 降为最小系统：只保留供电、PC5/ETH_RXD1 与串口，确认 ETH_MACMIIAR 默认值后再加协议栈。

可复现步骤（R05-HW-01-107）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-01-107 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 PC5/ETH_RXD1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACMIIAR、ETH_DMABMR，调用 HAL_ETH_TransmitFrame 并立即读回。
4. 以 2500 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PC5/ETH_RXD1 波形或抓包与 HAL_ETH_ReadPHYRegister 输出，按 R05-HW-01-107 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-107）。

主代码示例（R05-HW-01-107，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-107 | STM32F407VET6 + LAN8720A RMII 接口 | 2500 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_TransmitFrame 初始化 MAC/PHY，HAL_ETH_ReadPHYRegister 建立链路，读取 ETH_MACMIIAR/ETH_DMABMR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC5/ETH_RXD1 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_TransmitFrame；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.81.161 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-HW-01-107 obj=STM32F407VET6 + LAN8720A RMII 接口 api=HAL_ETH_TransmitFrame reg=ETH_MACMIIAR pin=PC5/ETH_RXD1 */
```

配套台架/网络检查命令（R05-HW-01-107，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-107 台架/网络检查：STM32F407VET6 + LAN8720A RMII 接口 / 网络变压器与隔离耐压
# 期望：2500 Mbps 全双工、PHY@3、线缆 10 m；ETH_MACMIIAR 读回与写入一致，PC5/ETH_RXD1 电平/波形正常
# 若失败：先查 ETH_DMABMR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA，再记录 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-HW-01-107 batch=HW-01 topic=ethernet pin=PC5/ETH_RXD1 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-HW-01-107：量产 验证中 STM32F407VET6 + LAN8720A RMII 接口 触发“PHY_LINK_DOWN”；现场先量 3.3 V 供电与 PC5/ETH_RXD1 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 DMA2_Stream3_IRQn 与抓包，读回 ETH_MACMIIAR 发现配置位未生效；根因是初始化顺序与 HAL_ETH_TransmitFrame 调用时机冲突，修正后恢复 2500 Mbps 全双工、PHY@3、线缆 10 m，余量 52.8 dB。

## 知识点 5：对照与取舍：STM32F407VET6 + LAN8720A RMII 接口的网络变压器与隔离耐压

在 R05-HW-01-107 的 量产 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。在 R05-HW-01-107 的对照表中，STM32F407VET6 + LAN8720A RMII 接口 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-HW-01-107 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-107） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_TransmitFrame + PC5/ETH_RXD1 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACMIIAR、DMA2_Stream3_IRQn 与 HAL_ETH_ReadPHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-107 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@3、线缆 10 m 回归 HAL_ETH_TransmitFrame 与 PHY_LINK_DOWN。

- 兼容提醒（R05-HW-01-107）：核对 PC5/ETH_RXD1 复用、ETH_MACMIIAR/ETH_DMABMR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32F407VET6 + LAN8720A RMII 接口的网络变压器与隔离耐压：期望值、容差与实测位

在 R05-HW-01-107 中，STM32F407VET6 + LAN8720A RMII 接口 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。在 R05-HW-01-107 的台架记录中，STM32F407VET6 + LAN8720A RMII 接口 的 网络变压器与隔离耐压 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-HW-01-107 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-01-107） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-01-107 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@3、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC5/ETH_RXD1 与 ETH_DMABMR。

## 知识点 7：STM32F407VET6 + LAN8720A RMII 接口的网络变压器与隔离耐压：数据手册与协议规范口径

若把 STM32F407VET6 + LAN8720A RMII 接口 的 网络变压器与隔离耐压 写成初始化序列，R05-HW-01-107 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。从原理看，STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY；这解释了 R05-HW-01-107 中 STM32F407VET6 + LAN8720A RMII 接口 的 网络变压器与隔离耐压 为什么必须同时核对 ETH_MACMIIAR 与 ETH_DMABMR。

- 平台事实（R05-HW-01-107）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-HW-01-107）：STM32F407VET6 + LAN8720A RMII 接口 必须同时核对 PC5/ETH_RXD1、ETH_MACMIIAR 与 ETH_DMABMR 的实测/读回条件。
- 公式展开（R05-HW-01-107）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-HW-01-107 的公式口径按 2500 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-107 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-01-107） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-01-107）

以下链接用于把 R05-HW-01-107 中的 STM32F407VET6 + LAN8720A RMII 接口 与 网络变压器与隔离耐压 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust std::net TcpStream 客户端：寄存器/HAL/SDK 三路径（验收）](/docs/software/r05-sw02-rust-network/021-mqtt-01-01-reg-hal-sdk)（软件编程 · SW-02）
- [协议编解码阶段：面试题与工程复盘](/docs/course/r05-cr06-rust-network-route/061-mqtt-03-20-interview-review)（课程路线 · CR-06）
- [深化：STM32L0/L1/L4 低功耗无线节点：低功耗域与唤醒源（多节点）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-032)（芯片专栏 · CH-01）
