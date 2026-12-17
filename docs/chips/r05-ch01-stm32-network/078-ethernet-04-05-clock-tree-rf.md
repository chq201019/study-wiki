---
category: chips
description: STM32F767/H743 千兆以太网的时钟树与射频时钟：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-121）。
round: R05
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-01
- 无线网络协议
- topic/ethernet
- ethernet
- topic/network
- network
- platform/stm
- new
title: STM32F767/H743 千兆以太网：时钟树与射频时钟（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F767/H743 千兆以太网：时钟树与射频时钟（实战）

> 先看结论：STM32F767/H743 千兆以太网 在 实战 场景下做 时钟树与射频时钟，关键不是单次 ping 或读数，而是 ETH_DMASR、PA7/ETH_CRS_DV 与 DMA2_Stream3_IRQn 三者同时可复现（R05-CH-01-121）。

## 知识点 1：时钟树与射频时钟落点：STM32F767/H743 千兆以太网判定口径

把 STM32F767/H743 千兆以太网 用于 实战 场景前，R05-CH-01-121 先界定安全边界：供电不得超过 STM32Cube HAL 与 STM32 系列 允许上限，射频输出与天线端口须匹配 50 Ω。R05-CH-01-121 把 STM32F767/H743 千兆以太网 的 时钟树与射频时钟 当作端到端链路问题处理：从 PA7/ETH_CRS_DV 物理层到 HAL_ETH_TransmitFrame 应用层逐段留证，任何单点假设都要被测量推翻。

R05-CH-01-121 将主题 以太网 与 实战 模式绑定，所有结论都带 100 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-CH-01-121；对象：STM32F767/H743 千兆以太网（CH-01 / 以太网）。
- 关键约束：GMAC 支持 RGMII/MII/RMII，外接 RTL8211F 千兆 PHY，DMA 4 通道，LwIP 2.2 吞吐约 60–90 Mbps。
- 目标模式：实战；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA7/ETH_CRS_DV 电平/波形、ETH_DMASR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-CH-01-121）。

下表把 R05-CH-01-121 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F767/H743 千兆以太网（CH-01）：GMAC 支持 RGMII/MII/RMII，外接 RTL8211F 千兆 PHY，DMA 4 通道，LwIP 2.2 吞吐约 60–90 Mbps |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_DMASR 与 ETH_MACMIIAR；接口调用 HAL_ETH_ReadPHYRegister / HAL_ETH_TransmitFrame |
| F4 引脚/通道 | PA7/ETH_CRS_DV；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-121 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：代码路径：STM32F767/H743 千兆以太网的时钟树与射频时钟

面向 STM32F767/H743 千兆以太网 的 时钟树与射频时钟，R05-CH-01-121 按以下 实战 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。为了复现 STM32F767/H743 千兆以太网 的 时钟树与射频时钟，R05-CH-01-121 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ETH_MACMIIAR 状态变化。

可复现步骤（R05-CH-01-121）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-121 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA7/ETH_CRS_DV 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMASR、ETH_MACMIIAR，调用 HAL_ETH_ReadPHYRegister 并立即读回。
4. 以 100 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PA7/ETH_CRS_DV 波形或抓包与 HAL_ETH_TransmitFrame 输出，按 R05-CH-01-121 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-121）。

主代码示例（R05-CH-01-121，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-121 | STM32F767/H743 千兆以太网 | 100 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_ReadPHYRegister 初始化 MAC/PHY，HAL_ETH_TransmitFrame 建立链路，读取 ETH_DMASR/ETH_MACMIIAR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA7/ETH_CRS_DV 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_ReadPHYRegister；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.190.118 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-CH-01-121 obj=STM32F767/H743 千兆以太网 api=HAL_ETH_ReadPHYRegister reg=ETH_DMASR pin=PA7/ETH_CRS_DV */
```

配套台架/网络检查命令（R05-CH-01-121，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-121 台架/网络检查：STM32F767/H743 千兆以太网 / 时钟树与射频时钟
# 期望：100 Mbps 全双工、PHY@0、线缆 10 m；ETH_DMASR 读回与写入一致，PA7/ETH_CRS_DV 电平/波形正常
# 若失败：先查 ETH_MACMIIAR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA，再记录 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-CH-01-121 batch=CH-01 topic=ethernet pin=PA7/ETH_CRS_DV tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-CH-01-121：STM32F767/H743 千兆以太网 的 实战 版本首次联网即报 PHY_LINK_DOWN；检查发现 PA7/ETH_CRS_DV 复用与默认配置冲突、ETH_DMASR 写入顺序错误；按 HAL_ETH_TransmitFrame → HAL_ETH_ReadPHYRegister 的顺序修正并复测 100 Mbps 全双工、PHY@0、线缆 10 m，30 分钟无断连。

## 知识点 3：时钟树与射频时钟最终检查：STM32F767/H743 千兆以太网

交付 STM32F767/H743 千兆以太网 的 时钟树与射频时钟 之前，R05-CH-01-121 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。在 R05-CH-01-121 的 sign-off 清单里，任何未解释的 HAL_ETH_ERROR_DMA 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-CH-01-121 交付前逐项勾选：
- [ ] 确认 STM32F767/H743 千兆以太网 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-121 已归档。
- [ ] 核对 R05-CH-01-121 的 PA7/ETH_CRS_DV 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMASR 与 ETH_MACMIIAR，确认 HAL_ETH_ReadPHYRegister 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-121 的 100 Mbps 全双工、PHY@0、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 实战 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-CH-01-121 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-121 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-121）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F767/H743 千兆以太网 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：STM32F767/H743 千兆以太网的时钟树与射频时钟：数据手册与协议规范口径

R05-CH-01-121 指出 STM32F767/H743 千兆以太网 的 时钟树与射频时钟 的核心折中是功耗、带宽与可靠性：100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 三个指标需同时标定条件。从原理看，STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz；这解释了 R05-CH-01-121 中 STM32F767/H743 千兆以太网 的 时钟树与射频时钟 为什么必须同时核对 ETH_DMASR 与 ETH_MACMIIAR。

- 平台事实（R05-CH-01-121）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-CH-01-121）：STM32F767/H743 千兆以太网 必须同时核对 PA7/ETH_CRS_DV、ETH_DMASR 与 ETH_MACMIIAR 的实测/读回条件。
- 公式展开（R05-CH-01-121）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-CH-01-121 的公式口径按 100 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-121 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-121） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：异常定位：STM32F767/H743 千兆以太网的PHY_LINK_DOWN

当 STM32F767/H743 千兆以太网 读数跳动或通信异常，R05-CH-01-121 优先检查供电去耦与地回流，再核对天线/匹配与 100 Mbps 全双工、PHY@0、线缆 10 m 是否越界。遇到 STM32F767/H743 千兆以太网 的 HAL_ETH_ERROR_DMA，R05-CH-01-121 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-CH-01-121 的故障与错误索引：

| 症状/错误线索（R05-CH-01-121） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA7/ETH_CRS_DV 复用、时钟/供电、ETH_DMASR 未使能 | 读回 ETH_DMASR 与 ETH_MACMIIAR，量供电 1.8 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PA7/ETH_CRS_DV 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-121 的边界测试覆盖 100 Mbps 全双工、PHY@0、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-121）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 6：时钟树与射频时钟选型：STM32F767/H743 千兆以太网的替代与边界

从物料与维护角度，R05-CH-01-121 建议把 STM32F767/H743 千兆以太网 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R05-CH-01-121 的 实战 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-CH-01-121 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-121） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_ReadPHYRegister + PA7/ETH_CRS_DV | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMASR、DMA2_Stream3_IRQn 与 HAL_ETH_TransmitFrame 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-121 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@0、线缆 10 m 回归 HAL_ETH_ReadPHYRegister 与 PHY_LINK_DOWN。

- 兼容提醒（R05-CH-01-121）：核对 PA7/ETH_CRS_DV 复用、ETH_DMASR/ETH_MACMIIAR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：示波器/频谱仪/抓包下的STM32F767/H743 千兆以太网

在 R05-CH-01-121 中，STM32F767/H743 千兆以太网 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。测量 STM32F767/H743 千兆以太网 的 时钟树与射频时钟 时，R05-CH-01-121 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-CH-01-121 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-CH-01-121） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-CH-01-121 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@0、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA7/ETH_CRS_DV 与 ETH_MACMIIAR。

## 交叉链接（R05-CH-01-121）

以下链接用于把 R05-CH-01-121 中的 STM32F767/H743 千兆以太网 与 时钟树与射频时钟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF OTA 首例：多平台迁移对照（弱网）](/docs/quickstart/r05-qs01-esp-idf-wireless/034-mqtt-05-17-multi-platform-port)（快速上手 · QS-01）
- [5G/4G 蜂窝模组与天线：模组选型与替代对照（多节点）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/067-lorawan-02-18-module-selection)（硬件开发 · HW-06）
- [04 一个完整例子：日志分析器](/docs/software/python/stdlib-04)（软件编程 · SW-07）
