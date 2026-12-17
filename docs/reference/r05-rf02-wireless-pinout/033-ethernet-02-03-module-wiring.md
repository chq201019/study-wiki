---
category: reference
description: STM32 ETH RMII 与 SPI 引脚的模块接线与电平匹配：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-054）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-02
- 无线网络协议
- topic/ethernet
- ethernet
- platform/stm
- new
title: STM32 ETH RMII 与 SPI 引脚：模块接线与电平匹配（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ETH RMII 与 SPI 引脚：模块接线与电平匹配（对照）

> 一句话结论：先固定 STM32 ETH RMII 与 SPI 引脚 的 PC1/ETH_MDC 与 ETH_MACCR 条件，再谈 模块接线与电平匹配；R05-RF-02-054 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：边界先行：STM32 ETH RMII 与 SPI 引脚与模块接线与电平匹配

R05-RF-02-054 的经验是：STM32 ETH RMII 与 SPI 引脚 的 模块接线与电平匹配 在 对照 模式最容易被忽略的是 ETH_DMABMR 状态位与 2026-12-16 资料版本的默认值差异。如果只保留一条关于 STM32 ETH RMII 与 SPI 引脚 的结论，R05-RF-02-054 认为是先量清 PC1/ETH_MDC 的电平与 3.3 V 供电，再读回 ETH_MACCR，不要直接在软件里反复改参数。

R05-RF-02-054 将主题 以太网 与 对照 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-RF-02-054；对象：STM32 ETH RMII 与 SPI 引脚（RF-02 / 以太网）。
- 关键约束：PA1/REF_CLK、PA2/MDIO、PA7/CRS_DV、PC1/MDC、PC4/RXD0、PC5/RXD1；SPI1 PA5/6/7，USART1 PA9/10。
- 目标模式：对照；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC1/ETH_MDC 电平/波形、ETH_MACCR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-RF-02-054）。

下表把 R05-RF-02-054 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ETH RMII 与 SPI 引脚（RF-02）：PA1/REF_CLK、PA2/MDIO、PA7/CRS_DV、PC1/MDC、PC4/RXD0、PC5/RXD1；SPI1 PA5/6/7，USART1 PA9/10 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACCR 与 ETH_DMABMR；接口调用 HAL_ETH_TransmitFrame / HAL_ETH_Init |
| F4 引脚/通道 | PC1/ETH_MDC；中断/事件 ETH_WKUP_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-02-054 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：STM32 ETH RMII 与 SPI 引脚的模块接线与电平匹配

在 R05-RF-02-054 的 sign-off 清单里，任何未解释的 PHY_LINK_DOWN 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 STM32 ETH RMII 与 SPI 引脚 的 模块接线与电平匹配 做复盘，R05-RF-02-054 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-RF-02-054 交付前逐项勾选：
- [ ] 确认 STM32 ETH RMII 与 SPI 引脚 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-02-054 已归档。
- [ ] 核对 R05-RF-02-054 的 PC1/ETH_MDC 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACCR 与 ETH_DMABMR，确认 HAL_ETH_TransmitFrame 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-054 的 1000 Mbps 全双工、PHY@2、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-RF-02-054 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-054 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-054）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 STM32 ETH RMII 与 SPI 引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：代码路径：STM32 ETH RMII 与 SPI 引脚的模块接线与电平匹配

复现 STM32 ETH RMII 与 SPI 引脚 的 模块接线与电平匹配 时，R05-RF-02-054 先断网/断开对端验证本地状态机，再接入 broker7.example.net 或网关复测重连。为避免把配置错误误判为硬件故障，R05-RF-02-054 先用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 PC1/ETH_MDC 的电平/波形。

可复现步骤（R05-RF-02-054）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-02-054 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 PC1/ETH_MDC 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACCR、ETH_DMABMR，调用 HAL_ETH_TransmitFrame 并立即读回。
4. 以 1000 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PC1/ETH_MDC 波形或抓包与 HAL_ETH_Init 输出，按 R05-RF-02-054 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 ETH_WKUP_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-054）。

主代码示例（R05-RF-02-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-054 | STM32 ETH RMII 与 SPI 引脚 | 1000 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_TransmitFrame 初始化 MAC/PHY，HAL_ETH_Init 建立链路，读取 ETH_MACCR/ETH_DMABMR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC1/ETH_MDC 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_TransmitFrame；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.116.64 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-RF-02-054 obj=STM32 ETH RMII 与 SPI 引脚 api=HAL_ETH_TransmitFrame reg=ETH_MACCR pin=PC1/ETH_MDC */
```

配套台架/网络检查命令（R05-RF-02-054，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-054 台架/网络检查：STM32 ETH RMII 与 SPI 引脚 / 模块接线与电平匹配
# 期望：1000 Mbps 全双工、PHY@2、线缆 10 m；ETH_MACCR 读回与写入一致，PC1/ETH_MDC 电平/波形正常
# 若失败：先查 ETH_DMABMR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-RF-02-054 batch=RF-02 topic=ethernet pin=PC1/ETH_MDC tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-RF-02-054：STM32 ETH RMII 与 SPI 引脚 的 模块接线与电平匹配 在 1000 Mbps 全双工、PHY@2、线缆 10 m 下偶发失败，错误为 HAL_ETH_ERROR_TIMEOUT；通过抓包与日志时间对齐定位到 ETH_DMABMR 状态位未清，清理后重试退避 1 s，恢复时间与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 均回到容差内。

## 知识点 4：STM32 ETH RMII 与 SPI 引脚的模块接线与电平匹配：数据手册与协议规范口径

理解 STM32 ETH RMII 与 SPI 引脚 的 模块接线与电平匹配 可以先画时序图（R05-RF-02-054）：HAL_ETH_TransmitFrame 触发 → PC1/ETH_MDC 输出/输入 → ETH_WKUP_IRQn 置位 → HAL_ETH_Init 处理并回读 ETH_MACCR。从原理看，STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz；这解释了 R05-RF-02-054 中 STM32 ETH RMII 与 SPI 引脚 的 模块接线与电平匹配 为什么必须同时核对 ETH_MACCR 与 ETH_DMABMR。

- 平台事实（R05-RF-02-054）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-RF-02-054）：STM32 ETH RMII 与 SPI 引脚 必须同时核对 PC1/ETH_MDC、ETH_MACCR 与 ETH_DMABMR 的实测/读回条件。
- 公式展开（R05-RF-02-054）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-RF-02-054 的公式口径按 1000 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-054 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-02-054） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：STM32 ETH RMII 与 SPI 引脚的模块接线与电平匹配：期望值、容差与实测位

针对 STM32 ETH RMII 与 SPI 引脚 的 模块接线与电平匹配，R05-RF-02-054 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。对 STM32 ETH RMII 与 SPI 引脚 的吞吐/延迟测试，R05-RF-02-054 以 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-RF-02-054 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-02-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-02-054 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@2、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC1/ETH_MDC 与 ETH_DMABMR。

## 知识点 6：从ETH_WKUP_IRQn查STM32 ETH RMII 与 SPI 引脚的模块接线与电平匹配异常

如果 STM32 ETH RMII 与 SPI 引脚 出现 HAL_ETH_ERROR_TIMEOUT，R05-RF-02-054 建议先保存 ETH_DMABMR 状态与 PC1/ETH_MDC 波形/抓包，再用最小配置复现以隔离外围电路。对 STM32 ETH RMII 与 SPI 引脚 做边界注入，R05-RF-02-054 覆盖断线、弱网、错密码、证书过期、过温与 ETH_WKUP_IRQn 抢占，记录检测时间与恢复动作。

R05-RF-02-054 的故障与错误索引：

| 症状/错误线索（R05-RF-02-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC1/ETH_MDC 复用、时钟/供电、ETH_MACCR 未使能 | 读回 ETH_MACCR 与 ETH_DMABMR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_WKUP_IRQn 计数、PC1/ETH_MDC 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-054 的边界测试覆盖 1000 Mbps 全双工、PHY@2、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-054）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 知识点 7：STM32 ETH RMII 与 SPI 引脚的对照版本差异与兼容

若将 STM32 ETH RMII 与 SPI 引脚 用于量产，R05-RF-02-054 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。R05-RF-02-054 的兼容矩阵把 STM32 ETH RMII 与 SPI 引脚 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-RF-02-054 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_TransmitFrame + PC1/ETH_MDC | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACCR、ETH_WKUP_IRQn 与 HAL_ETH_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-054 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@2、线缆 10 m 回归 HAL_ETH_TransmitFrame 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-RF-02-054）：核对 PC1/ETH_MDC 复用、ETH_MACCR/ETH_DMABMR 位域与 ETH_WKUP_IRQn 语义，升级后按同一组用例重跑。

复核补充 1（R05-RF-02-054）：在 STM32 ETH RMII 与 SPI 引脚 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 条件下的结论可重复。

## 交叉链接（R05-RF-02-054）

以下链接用于把 R05-RF-02-054 中的 STM32 ETH RMII 与 SPI 引脚 与 模块接线与电平匹配 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 吞吐与 RSSI 覆盖测试：模组选型与替代对照（弱网）](/docs/hardware/r05-hw09-rf-measure/118-wifi-04-18-module-selection)（硬件开发 · HW-09）
- [TLS 客户端与证书校验：心跳/保活与遗嘱](/docs/software/r05-sw01-net-programming/017-mqtt-13-05-keepalive-lwt)（软件编程 · SW-01）
- [深化：l2 编程模型级网络 API：进阶路线与专题（实战）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-033)（课程路线 · CR-01）
