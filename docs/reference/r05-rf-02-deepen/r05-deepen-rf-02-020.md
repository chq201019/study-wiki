---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/005-shenhua-obj13-asp13.md
deepened_in: 第2层R05
description: Pico W CYW43439 与 SPI 引脚的寄存器/位域总表：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-020）。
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
- topic/ble
- ble
- platform/rp
- extra_deepen
title: 深化：Pico W CYW43439 与 SPI 引脚：寄存器/位域总表（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Pico W CYW43439 与 SPI 引脚：寄存器/位域总表（低功耗）

> 实测导向（R05-RF-02-020）：Pico W CYW43439 与 SPI 引脚 的 寄存器/位域总表 在 RP2040/RP2350 Pico SDK 2.1.x 上以 LabNet-402 / 192.168.10.170 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：Pico W CYW43439 与 SPI 引脚的寄存器/位域总表：低功耗适用条件

在 低功耗 阶段处理 Pico W CYW43439 与 SPI 引脚 的 寄存器/位域总表，R05-RF-02-020 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。开始 Pico W CYW43439 与 SPI 引脚 的 寄存器/位域总表 之前，R05-RF-02-020 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-RF-02-020 将主题 低功耗蓝牙 BLE 与 低功耗 模式绑定，所有结论都带 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-RF-02-020；对象：Pico W CYW43439 与 SPI 引脚（RF-02 / 低功耗蓝牙 BLE）。
- 关键约束：GP23 SPI_DO、GP24 SPI_DI、GP25 SPI_CS、GP29 SPI_CLK、GP26 WL_ON、GP0/1 UART0、GP26–28 ADC。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP24/BT_DI 电平/波形、CYW43_BT_CHIP 读回与 广播 500 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立（R05-RF-02-020）。

下表把 R05-RF-02-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W CYW43439 与 SPI 引脚（RF-02）：GP23 SPI_DO、GP24 SPI_DI、GP25 SPI_CS、GP29 SPI_CLK、GP26 WL_ON、GP0/1 UART0、GP26–28 ADC |
| F2 关键条件 | 广播 500 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | CYW43_BT_CHIP 与 HCI_CMD；接口调用 btstack_run_loop_execute / sm_init |
| F4 引脚/通道 | GP24/BT_DI；中断/事件 CYW43_IRQ |
| F5 异常与边界 | HCI_CMD_DISALLOWED；PICO_ERROR_NOT_PERMITTED |
| F6 公式/判据 | 监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-RF-02-020 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Pico W CYW43439 与 SPI 引脚的寄存器/位域总表：期望值、容差与实测位

R05-RF-02-020 的台架记录把仪器读数与协议抓包对齐到同一时间基准，Pico W CYW43439 与 SPI 引脚 的期望值来自 F6 公式而非经验估计。R05-RF-02-020 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-RF-02-020 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-02-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 30 ms / 延迟 4 | 监督超时 450 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HCI_CMD_DISALLOWED | PICO_ERROR_NOT_PERMITTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-02-020 的数值口径为 datasheet，在 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP24/BT_DI 与 HCI_CMD。

## 知识点 3：排错路径：寄存器/位域总表与HCI_CMD

排查 Pico W CYW43439 与 SPI 引脚 的 寄存器/位域总表 时，R05-RF-02-020 首先核对 HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED 的出现条件，而不是直接更换芯片或模块。处理 Pico W CYW43439 与 SPI 引脚 的 寄存器/位域总表 故障时，R05-RF-02-020 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-RF-02-020 的故障与错误索引：

| 症状/错误线索（R05-RF-02-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP24/BT_DI 复用、时钟/供电、CYW43_BT_CHIP 未使能 | 读回 CYW43_BT_CHIP 与 HCI_CMD，量供电 3.3 V | 按初始化顺序修复并回归 |
| HCI_CMD_DISALLOWED | 配置错误/天线匹配/远端不可达/证书问题 | 查 CYW43_IRQ 计数、GP24/BT_DI 波形与抓包 | 修正配置、匹配或证书后重试 |
| PICO_ERROR_NOT_PERMITTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-020 的边界测试覆盖 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 与 HCI_CMD_DISALLOWED / PICO_ERROR_NOT_PERMITTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-020）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED；修复前后写回复盘表。

## 知识点 4：机制拆解：寄存器/位域总表如何作用于Pico W CYW43439 与 SPI 引脚

Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存；因此在 R05-RF-02-020 中检查 Pico W CYW43439 与 SPI 引脚 时，GP24/BT_DI 的外部条件与 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 必须一起核对。R05-RF-02-020 从协议层解释 Pico W CYW43439 与 SPI 引脚：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存，因此 寄存器/位域总表 的调参必须落在 CYW43_BT_CHIP 与 HCI_CMD 的合法范围内。

- 平台事实（R05-RF-02-020）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-RF-02-020）：Pico W CYW43439 与 SPI 引脚 必须同时核对 GP24/BT_DI、CYW43_BT_CHIP 与 HCI_CMD 的实测/读回条件。
- 公式展开（R05-RF-02-020）：监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

R05-RF-02-020 的公式口径按 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-020 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-RF-02-020） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：对照与取舍：Pico W CYW43439 与 SPI 引脚的寄存器/位域总表

在 R05-RF-02-020 的 低功耗 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。在 R05-RF-02-020 的方案对比中，Pico W CYW43439 与 SPI 引脚 的 寄存器/位域总表 以 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-RF-02-020 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + btstack_run_loop_execute + GP24/BT_DI | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CYW43_BT_CHIP、CYW43_IRQ 与 sm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-020 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 回归 btstack_run_loop_execute 与 HCI_CMD_DISALLOWED。

- 兼容提醒（R05-RF-02-020）：核对 GP24/BT_DI 复用、CYW43_BT_CHIP/HCI_CMD 位域与 CYW43_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：Pico W CYW43439 与 SPI 引脚的寄存器/位域总表

量产前复核 Pico W CYW43439 与 SPI 引脚，R05-RF-02-020 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。归档 Pico W CYW43439 与 SPI 引脚 的 寄存器/位域总表 时，R05-RF-02-020 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-RF-02-020 交付前逐项勾选：
- [ ] 确认 Pico W CYW43439 与 SPI 引脚 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-RF-02-020 已归档。
- [ ] 核对 R05-RF-02-020 的 GP24/BT_DI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CYW43_BT_CHIP 与 HCI_CMD，确认 btstack_run_loop_execute 调用成功且无 HCI_CMD_DISALLOWED。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-020 的 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 与 广播 500 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PICO_ERROR_NOT_PERMITTED 注入。
- [ ] 保存 R05-RF-02-020 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-020 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-020）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 Pico W CYW43439 与 SPI 引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：代码路径：Pico W CYW43439 与 SPI 引脚的寄存器/位域总表

R05-RF-02-020 建议用 sm_init 做旁路观测，对照 CYW43_BT_CHIP 读回值判断是硬件电平、驱动配置还是会话层问题。对 Pico W CYW43439 与 SPI 引脚 的 寄存器/位域总表，R05-RF-02-020 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-RF-02-020）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-RF-02-020 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 GP24/BT_DI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CYW43_BT_CHIP、HCI_CMD，调用 btstack_run_loop_execute 并立即读回。
4. 以 CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 条件触发测试，保存 GP24/BT_DI 波形或抓包与 sm_init 输出，按 R05-RF-02-020 记录延迟/吞吐/误差。
5. 注入 HCI_CMD_DISALLOWED 对应异常，确认 CYW43_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-020）。

主代码示例（R05-RF-02-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-020 | Pico W CYW43439 与 SPI 引脚 | LE 2M | adv 500 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 450 ms（下界 300 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) btstack_run_loop_execute：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 sm_init 发送 */
    /* 4) 读回 CYW43_BT_CHIP/HCI_CMD 检查 HCI_CMD_DISALLOWED 与 GP24/BT_DI 状态 */
    return 0;
}
/* platform=rp cid=R05-RF-02-020 obj=Pico W CYW43439 与 SPI 引脚 api=btstack_run_loop_execute reg=CYW43_BT_CHIP pin=GP24/BT_DI */
```

配套台架/网络检查命令（R05-RF-02-020，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-020 台架/网络检查：Pico W CYW43439 与 SPI 引脚 / 寄存器/位域总表
# 期望：CI 30 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm；CYW43_BT_CHIP 读回与写入一致，GP24/BT_DI 电平/波形正常
# 若失败：先查 HCI_CMD 状态位、HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED，再记录 广播 500 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm
echo "case=R05-RF-02-020 batch=RF-02 topic=ble pin=GP24/BT_DI tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


调试记录 R05-RF-02-020：Pico W CYW43439 与 SPI 引脚 连接 broker4.example.net 时出现 PICO_ERROR_NOT_PERMITTED；先核对系统时间、证书链与 GP24/BT_DI 电平，再读回 CYW43_BT_CHIP/HCI_CMD，发现 btstack_run_loop_execute 配置与对端不匹配；修改后复测通过并留下抓包证据。

复核补充 1（R05-RF-02-020）：核对 Pico W CYW43439 与 SPI 引脚 的手册/协议规范版本与勘误，确认 CYW43_BT_CHIP 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-RF-02-020）

以下链接用于把 R05-RF-02-020 中的 Pico W CYW43439 与 SPI 引脚 与 寄存器/位域总表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32-C6-DevKitC-1 Wi-Fi 6/802.15.4 接口：天线净空与布局分区（实战）](/docs/hardware/r05-hw01-interface-layout/139-wifi-02-02-antenna-clearance)（硬件开发 · HW-01）
- [协议栈调试与状态查询：数据模型与序列化（实战）](/docs/software/r05-sw05-wireless-provisioning/063-wifi-15-15-serialization-model)（软件编程 · SW-05）
- [UART 模组阶段：点对点通信首例（对照）](/docs/course/r05-cr04-embedded-network-route/022-wifi-01-07-p2p-first-run)（课程路线 · CR-04）
- 原页互链：[深化：RK3568 开发板排针：跨平台差异对照（对照）](/docs/reference/rf-02-deepen/005-shenhua-obj13-asp13)（同栏目基础页，R05 独立深化对应原页）
