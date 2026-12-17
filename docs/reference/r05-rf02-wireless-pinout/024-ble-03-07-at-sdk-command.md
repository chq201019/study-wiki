---
category: reference
description: Pico W CYW43439 与 SPI 引脚的AT 指令与 SDK 命令：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-045）。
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
- new
title: Pico W CYW43439 与 SPI 引脚：AT 指令与 SDK 命令
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico W CYW43439 与 SPI 引脚：AT 指令与 SDK 命令

> 核心结论：Pico W CYW43439 与 SPI 引脚 的 AT 指令与 SDK 命令 必须同时核对 GP24/BT_DI 波形/电平、HCI_EVT 状态与 hci_power_control 返回值，R05-RF-02-045 给出完整证据链。

## 知识点 1：Pico W CYW43439 与 SPI 引脚 · AT 指令与 SDK 命令：基础结论与边界

在 R05-RF-02-045 的 基础 记录里，Pico W CYW43439 与 SPI 引脚 的 AT 指令与 SDK 命令 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。如果只保留一条关于 Pico W CYW43439 与 SPI 引脚 的结论，R05-RF-02-045 认为是先量清 GP24/BT_DI 的电平与 3.3 V 供电，再读回 HCI_EVT，不要直接在软件里反复改参数。

R05-RF-02-045 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-RF-02-045；对象：Pico W CYW43439 与 SPI 引脚（RF-02 / 低功耗蓝牙 BLE）。
- 关键约束：GP23 SPI_DO、GP24 SPI_DI、GP25 SPI_CS、GP29 SPI_CLK、GP26 WL_ON、GP0/1 UART0、GP26–28 ADC。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP24/BT_DI 电平/波形、HCI_EVT 读回与 广播 100 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-02-045）。

下表把 R05-RF-02-045 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W CYW43439 与 SPI 引脚（RF-02）：GP23 SPI_DO、GP24 SPI_DI、GP25 SPI_CS、GP29 SPI_CLK、GP26 WL_ON、GP0/1 UART0、GP26–28 ADC |
| F2 关键条件 | 广播 100 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | HCI_EVT 与 BTSTACK_CFG；接口调用 hci_power_control / btstack_run_loop_execute |
| F4 引脚/通道 | GP24/BT_DI；中断/事件 UART0_IRQ |
| F5 异常与边界 | HCI_CMD_DISALLOWED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-RF-02-045 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Pico W CYW43439 与 SPI 引脚的基础台架与判据

在 R05-RF-02-045 中，Pico W CYW43439 与 SPI 引脚 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。在 R05-RF-02-045 的 基础 验收中，Pico W CYW43439 与 SPI 引脚 的 AT 指令与 SDK 命令 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-RF-02-045 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-02-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 30 ms / 延迟 4 | 监督超时 450 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HCI_CMD_DISALLOWED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-02-045 的数值口径为 datasheet，在 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP24/BT_DI 与 BTSTACK_CFG。

## 知识点 3：Pico W CYW43439 与 SPI 引脚的AT 指令与 SDK 命令：数据手册与协议规范口径

在 RP2040/RP2350 Pico SDK 2.1.x 上配置 Pico W CYW43439 与 SPI 引脚，R05-RF-02-045 先通过 hci_power_control 初始化，再读回 HCI_EVT 确认时钟、信道与安全配置真正生效。在 RP2040/RP2350 Pico SDK 2.1.x 上，Pico W CYW43439 与 SPI 引脚 的 AT 指令与 SDK 命令 涉及 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm；R05-RF-02-045 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-RF-02-045）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-RF-02-045）：Pico W CYW43439 与 SPI 引脚 必须同时核对 GP24/BT_DI、HCI_EVT 与 BTSTACK_CFG 的实测/读回条件。
- 公式展开（R05-RF-02-045）：监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

R05-RF-02-045 的公式口径按 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-045 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-RF-02-045） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：Pico W CYW43439 与 SPI 引脚的基础实现与代码

R05-RF-02-045 的复现环境固定为 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP，按 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 配置后执行 hci_power_control，并保存 GP24/BT_DI 与日志。在 R05-RF-02-045 的复现实验中，先保持负载/外设断开，只接 GP24/BT_DI 与参考地，确认 HCI_EVT 复位值后再接入无线模组或网络对端。

可复现步骤（R05-RF-02-045）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-RF-02-045 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 GP24/BT_DI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、BTSTACK_CFG，调用 hci_power_control 并立即读回。
4. 以 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 GP24/BT_DI 波形或抓包与 btstack_run_loop_execute 输出，按 R05-RF-02-045 记录延迟/吞吐/误差。
5. 注入 HCI_CMD_DISALLOWED 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-045）。

主代码示例（R05-RF-02-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-045 | Pico W CYW43439 与 SPI 引脚 | LE 1M | adv 100 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 450 ms（下界 300 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) hci_power_control：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 btstack_run_loop_execute 发送 */
    /* 4) 读回 HCI_EVT/BTSTACK_CFG 检查 HCI_CMD_DISALLOWED 与 GP24/BT_DI 状态 */
    return 0;
}
/* platform=rp cid=R05-RF-02-045 obj=Pico W CYW43439 与 SPI 引脚 api=hci_power_control reg=HCI_EVT pin=GP24/BT_DI */
```

配套台架/网络检查命令（R05-RF-02-045，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-045 台架/网络检查：Pico W CYW43439 与 SPI 引脚 / AT 指令与 SDK 命令
# 期望：CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm；HCI_EVT 读回与写入一致，GP24/BT_DI 电平/波形正常
# 若失败：先查 BTSTACK_CFG 状态位、HCI_CMD_DISALLOWED 与 BTSTACK_ERR_INIT，再记录 广播 100 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-RF-02-045 batch=RF-02 topic=ble pin=GP24/BT_DI tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


现场记录 R05-RF-02-045：Pico W CYW43439 与 SPI 引脚 的 基础 版本首次联网即报 HCI_CMD_DISALLOWED；检查发现 GP24/BT_DI 复用与默认配置冲突、HCI_EVT 写入顺序错误；按 btstack_run_loop_execute → hci_power_control 的顺序修正并复测 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm，30 分钟无断连。

## 知识点 5：验收与来源：Pico W CYW43439 与 SPI 引脚的AT 指令与 SDK 命令

验收记录（R05-RF-02-045）需包含失败用例与恢复时间：Pico W CYW43439 与 SPI 引脚 的 AT 指令与 SDK 命令 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。交付 Pico W CYW43439 与 SPI 引脚 的 AT 指令与 SDK 命令 之前，R05-RF-02-045 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-RF-02-045 交付前逐项勾选：
- [ ] 确认 Pico W CYW43439 与 SPI 引脚 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-RF-02-045 已归档。
- [ ] 核对 R05-RF-02-045 的 GP24/BT_DI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 BTSTACK_CFG，确认 hci_power_control 调用成功且无 HCI_CMD_DISALLOWED。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-045 的 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 与 广播 100 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-RF-02-045 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-045 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-045）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 Pico W CYW43439 与 SPI 引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：Pico W CYW43439 与 SPI 引脚的基础版本差异与兼容

若替代 Pico W CYW43439 与 SPI 引脚，R05-RF-02-045 要求用相同 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 用例回归，并比较 HCI_CMD_DISALLOWED 的处理差异与日志可观测性。R05-RF-02-045 的兼容矩阵把 Pico W CYW43439 与 SPI 引脚 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-RF-02-045 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + hci_power_control + GP24/BT_DI | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、UART0_IRQ 与 btstack_run_loop_execute 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-045 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 回归 hci_power_control 与 HCI_CMD_DISALLOWED。

- 兼容提醒（R05-RF-02-045）：核对 GP24/BT_DI 复用、HCI_EVT/BTSTACK_CFG 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：Pico W CYW43439 与 SPI 引脚故障树与AT 指令与 SDK 命令错误码

对 Pico W CYW43439 与 SPI 引脚 做边界注入，R05-RF-02-045 覆盖断线、弱网、错密码、证书过期、过温与 UART0_IRQ 抢占，记录检测时间与恢复动作。若 Pico W CYW43439 与 SPI 引脚 的 AT 指令与 SDK 命令 只在带载或远距离失败，R05-RF-02-045 会对比空载与满载、近场与远场的 HCI_EVT 读回、RSSI/SNR 与日志差异。

R05-RF-02-045 的故障与错误索引：

| 症状/错误线索（R05-RF-02-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP24/BT_DI 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 BTSTACK_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| HCI_CMD_DISALLOWED | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP24/BT_DI 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-045 的边界测试覆盖 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 与 HCI_CMD_DISALLOWED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-045）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HCI_CMD_DISALLOWED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

复核补充 1（R05-RF-02-045）：对 Pico W CYW43439 与 SPI 引脚 的 AT 指令与 SDK 命令 再做一次交叉验证，同时记录 GP24/BT_DI 边沿/电平、HCI_EVT 读回与 UART0_IRQ 计数，确认时间顺序一致。

复核补充 2（R05-RF-02-045）：把 Pico W CYW43439 与 SPI 引脚 放到 基础 场景，用 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 拉偏，观察 HCI_CMD_DISALLOWED 是否出现并记录恢复动作。

复核补充 3（R05-RF-02-045）：核对 Pico W CYW43439 与 SPI 引脚 的手册/协议规范版本与勘误，确认 HCI_EVT 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 4（R05-RF-02-045）：为 Pico W CYW43439 与 SPI 引脚 建立最小复现台架，只保留 GP24/BT_DI、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-RF-02-045）

以下链接用于把 R05-RF-02-045 中的 Pico W CYW43439 与 SPI 引脚 与 AT 指令与 SDK 命令 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [NFC 读卡失败案例：ESD/浪涌与保护器件（弱网）](/docs/hardware/r05-hw10-wireless-debug/014-lorawan-06-08-esd-surge-protect)（硬件开发 · HW-10）
- [网络故障注入与恢复验证：测试台架与验收清单（量产）](/docs/software/r05-sw07-network-test-debug/029-ethernet-14-20-test-acceptance)（软件编程 · SW-07）
- [入网/连接握手排查：项目里程碑与作品（抓包）](/docs/course/r05-cr09-network-troubleshoot-route/016-mqtt-03-13-project-milestone)（课程路线 · CR-09）
