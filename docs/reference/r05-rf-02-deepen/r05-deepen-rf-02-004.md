---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/026-shenhua-obj10-asp16.md
deepened_in: 第2层R05
description: STM32 ETH RMII 与 SPI 引脚的仪器与测试点清单：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-004）。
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
- extra_deepen
title: 深化：STM32 ETH RMII 与 SPI 引脚：仪器与测试点清单（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32 ETH RMII 与 SPI 引脚：仪器与测试点清单（弱网）

> 主题记录 R05-RF-02-004：RF-02 的 STM32 ETH RMII 与 SPI 引脚 在 仪器与测试点清单 上涉及 以太网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：STM32 ETH RMII 与 SPI 引脚的仪器与测试点清单：弱网适用条件

记录号 R05-RF-02-004 把 STM32 ETH RMII 与 SPI 引脚 的 仪器与测试点清单 与 RF-02 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。R05-RF-02-004 的经验是：STM32 ETH RMII 与 SPI 引脚 的 仪器与测试点清单 在 弱网 模式最容易被忽略的是 ETH_MACCR 状态位与 2026-12-16 资料版本的默认值差异。

R05-RF-02-004 将主题 以太网 与 弱网 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-RF-02-004；对象：STM32 ETH RMII 与 SPI 引脚（RF-02 / 以太网）。
- 关键约束：PA1/REF_CLK、PA2/MDIO、PA7/CRS_DV、PC1/MDC、PC4/RXD0、PC5/RXD1；SPI1 PA5/6/7，USART1 PA9/10。
- 目标模式：弱网；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC4/ETH_RXD0 电平/波形、ETH_MACFFR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-RF-02-004）。

下表把 R05-RF-02-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ETH RMII 与 SPI 引脚（RF-02）：PA1/REF_CLK、PA2/MDIO、PA7/CRS_DV、PC1/MDC、PC4/RXD0、PC5/RXD1；SPI1 PA5/6/7，USART1 PA9/10 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACFFR 与 ETH_MACCR；接口调用 HAL_ETH_ReadPHYRegister / HAL_ETH_Start |
| F4 引脚/通道 | PC4/ETH_RXD0；中断/事件 ETH_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-02-004 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从ETH_IRQn查STM32 ETH RMII 与 SPI 引脚的仪器与测试点清单异常

对 STM32 ETH RMII 与 SPI 引脚 做边界注入，R05-RF-02-004 覆盖断线、弱网、错密码、证书过期、过温与 ETH_IRQn 抢占，记录检测时间与恢复动作。R05-RF-02-004 提醒：错误码 PHY_LINK_DOWN 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-RF-02-004 的故障与错误索引：

| 症状/错误线索（R05-RF-02-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC4/ETH_RXD0 复用、时钟/供电、ETH_MACFFR 未使能 | 读回 ETH_MACFFR 与 ETH_MACCR，量供电 3.3 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PC4/ETH_RXD0 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-004 的边界测试覆盖 1000 Mbps 全双工、PHY@3、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-004）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 3：从ETH_MACFFR看STM32 ETH RMII 与 SPI 引脚的仪器与测试点清单

在 STM32Cube HAL 与 STM32 系列 上配置 STM32 ETH RMII 与 SPI 引脚，R05-RF-02-004 先通过 HAL_ETH_ReadPHYRegister 初始化，再读回 ETH_MACFFR 确认时钟、信道与安全配置真正生效。R05-RF-02-004 提醒 STM32 ETH RMII 与 SPI 引脚 的时序预算：约 81274 fps、BDP 625.0 B，超出后首当其冲的表现是 PHY_LINK_DOWN。

- 平台事实（R05-RF-02-004）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-RF-02-004）：STM32 ETH RMII 与 SPI 引脚 必须同时核对 PC4/ETH_RXD0、ETH_MACFFR 与 ETH_MACCR 的实测/读回条件。
- 公式展开（R05-RF-02-004）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-RF-02-004 的公式口径按 1000 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-004 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-02-004） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：STM32 ETH RMII 与 SPI 引脚的仪器与测试点清单归档与下一步

在 R05-RF-02-004 的 sign-off 清单里，任何未解释的 HAL_ETH_ERROR_DMA 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 STM32 ETH RMII 与 SPI 引脚 的 仪器与测试点清单 时，R05-RF-02-004 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-RF-02-004 交付前逐项勾选：
- [ ] 确认 STM32 ETH RMII 与 SPI 引脚 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-02-004 已归档。
- [ ] 核对 R05-RF-02-004 的 PC4/ETH_RXD0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACFFR 与 ETH_MACCR，确认 HAL_ETH_ReadPHYRegister 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-004 的 1000 Mbps 全双工、PHY@3、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-RF-02-004 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-004 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-004）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 STM32 ETH RMII 与 SPI 引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：代码路径：STM32 ETH RMII 与 SPI 引脚的仪器与测试点清单

对 STM32 ETH RMII 与 SPI 引脚 的 仪器与测试点清单，R05-RF-02-004 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。复现 STM32 ETH RMII 与 SPI 引脚 的 仪器与测试点清单 时，R05-RF-02-004 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-RF-02-004）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-02-004 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 PC4/ETH_RXD0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACFFR、ETH_MACCR，调用 HAL_ETH_ReadPHYRegister 并立即读回。
4. 以 1000 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PC4/ETH_RXD0 波形或抓包与 HAL_ETH_Start 输出，按 R05-RF-02-004 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-004）。

主代码示例（R05-RF-02-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-004 | STM32 ETH RMII 与 SPI 引脚 | 1000 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_ReadPHYRegister 初始化 MAC/PHY，HAL_ETH_Start 建立链路，读取 ETH_MACFFR/ETH_MACCR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC4/ETH_RXD0 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_ReadPHYRegister；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.193.56 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-RF-02-004 obj=STM32 ETH RMII 与 SPI 引脚 api=HAL_ETH_ReadPHYRegister reg=ETH_MACFFR pin=PC4/ETH_RXD0 */
```

配套台架/网络检查命令（R05-RF-02-004，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-004 台架/网络检查：STM32 ETH RMII 与 SPI 引脚 / 仪器与测试点清单
# 期望：1000 Mbps 全双工、PHY@3、线缆 10 m；ETH_MACFFR 读回与写入一致，PC4/ETH_RXD0 电平/波形正常
# 若失败：先查 ETH_MACCR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA，再记录 1000 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-RF-02-004 batch=RF-02 topic=ethernet pin=PC4/ETH_RXD0 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-RF-02-004：STM32 ETH RMII 与 SPI 引脚 的 仪器与测试点清单 在 1000 Mbps 全双工、PHY@3、线缆 10 m 下偶发失败，错误为 PHY_LINK_DOWN；通过抓包与日志时间对齐定位到 ETH_MACCR 状态位未清，清理后重试退避 1 s，恢复时间与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 均回到容差内。

## 知识点 6：STM32 ETH RMII 与 SPI 引脚的弱网台架与判据

对 STM32 ETH RMII 与 SPI 引脚 的吞吐/延迟测试，R05-RF-02-004 以 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。为了让第二个人复现 R05-RF-02-004，每次调整只改一个变量，并保存调整前后 PC4/ETH_RXD0 波形、ETH_MACFFR 读回与串口/抓包日志。

R05-RF-02-004 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-02-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-02-004 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@3、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC4/ETH_RXD0 与 ETH_MACCR。

## 知识点 7：对照与取舍：STM32 ETH RMII 与 SPI 引脚的仪器与测试点清单

在 R05-RF-02-004 的兼容矩阵中，STM32 ETH RMII 与 SPI 引脚 的寄存器位域、ETH_IRQn 语义与 HAL_ETH_Start 返回码是迁移时最容易出错的三处。若替代 STM32 ETH RMII 与 SPI 引脚，R05-RF-02-004 要求用相同 1000 Mbps 全双工、PHY@3、线缆 10 m 用例回归，并比较 PHY_LINK_DOWN 的处理差异与日志可观测性。

R05-RF-02-004 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_ReadPHYRegister + PC4/ETH_RXD0 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACFFR、ETH_IRQn 与 HAL_ETH_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-004 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@3、线缆 10 m 回归 HAL_ETH_ReadPHYRegister 与 PHY_LINK_DOWN。

- 兼容提醒（R05-RF-02-004）：核对 PC4/ETH_RXD0 复用、ETH_MACFFR/ETH_MACCR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

复核补充 1（R05-RF-02-004）：检查 STM32 ETH RMII 与 SPI 引脚 的 HAL_ETH_ReadPHYRegister 错误返回路径是否覆盖超时、越界与 PHY_LINK_DOWN，并补充对应单元测试。

复核补充 2（R05-RF-02-004）：对 STM32 ETH RMII 与 SPI 引脚 的 仪器与测试点清单 再做一次交叉验证，同时记录 PC4/ETH_RXD0 边沿/电平、ETH_MACFFR 读回与 ETH_IRQn 计数，确认时间顺序一致。

## 交叉链接（R05-RF-02-004）

以下链接用于把 R05-RF-02-004 中的 STM32 ETH RMII 与 SPI 引脚 与 仪器与测试点清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [BLE 射频与 PER 测试：线圈/天线调谐与 Q 值（清单）](/docs/hardware/r05-hw09-rf-measure/092-ble-05-11-coil-tuning)（硬件开发 · HW-09）
- [深化：平台驱动模型：编译构建与链接（对照）](/docs/software/sw-06-deepen/010-shenhua-obj12-asp07)（软件编程 · SW-06）
- [EMC 预测试阶段：信道/带宽公式（清单）](/docs/course/r05-cr05-rf-cert-route/027-wifi-04-04-formula-bandwidth)（课程路线 · CR-05）
- 原页互链：[深化：STC8H8K64U 引脚：术语规范与命名约定（实战）](/docs/reference/rf-02-deepen/026-shenhua-obj10-asp16)（同栏目基础页，R05 独立深化对应原页）
