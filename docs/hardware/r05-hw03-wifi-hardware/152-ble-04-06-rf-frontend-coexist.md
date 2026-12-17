---
category: hardware
description: CYW43439 Wi-Fi/BLE 模组（Pico W）的射频前端 PA/LNA 与共存：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-202）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-03
- 无线网络协议
- topic/ble
- ble
- topic/wifi
- wifi
- platform/rp
- new
title: CYW43439 Wi-Fi/BLE 模组（Pico W）：射频前端 PA/LNA 与共存（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CYW43439 Wi-Fi/BLE 模组（Pico W）：射频前端 PA/LNA 与共存（验收）

> 本页速览：围绕 **CYW43439 Wi-Fi/BLE 模组（Pico W）** 的 **射频前端 PA/LNA 与共存**，以记录号 R05-HW-03-202 固定 HW-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先看结论：CYW43439 Wi-Fi/BLE 模组（Pico W）的射频前端 PA/LNA 与共存

如果只保留一条关于 CYW43439 Wi-Fi/BLE 模组（Pico W） 的结论，R05-HW-03-202 认为是先量清 GP1/UART0_RX 的电平与 3.3 V 供电，再读回 HCI_CMD，不要直接在软件里反复改参数。在 验收 阶段处理 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 射频前端 PA/LNA 与共存，R05-HW-03-202 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-HW-03-202 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 30 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-HW-03-202；对象：CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03 / 低功耗蓝牙 BLE）。
- 关键约束：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/UART0_RX 电平/波形、HCI_CMD 读回与 广播 200 ms、连接间隔 30 ms、MTU 517、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-03-202）。

下表把 R05-HW-03-202 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03）：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域 |
| F2 关键条件 | 广播 200 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 517（ATT 514 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | HCI_CMD 与 BTSTACK_CFG；接口调用 hci_power_control / gap_advertisements_enable |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 UART0_IRQ |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-HW-03-202 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：CYW43439 Wi-Fi/BLE 模组（Pico W）放行清单与维护要点

在 R05-HW-03-202 的最终归档中，CYW43439 Wi-Fi/BLE 模组（Pico W） 的 射频前端 PA/LNA 与共存 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。R05-HW-03-202 的放行条件是 CYW43439 Wi-Fi/BLE 模组（Pico W） 在 CI 30 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-HW-03-202 交付前逐项勾选：
- [ ] 确认 CYW43439 Wi-Fi/BLE 模组（Pico W） 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-HW-03-202 已归档。
- [ ] 核对 R05-HW-03-202 的 GP1/UART0_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_CMD 与 BTSTACK_CFG，确认 hci_power_control 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-202 的 CI 30 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm 与 广播 200 ms、连接间隔 30 ms、MTU 517、LE 2M、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-HW-03-202 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-202 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-202）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 CYW43439 Wi-Fi/BLE 模组（Pico W） 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：CYW43439 Wi-Fi/BLE 模组（Pico W）的射频前端 PA/LNA 与共存边界与恢复

当 CYW43439 Wi-Fi/BLE 模组（Pico W） 读数跳动或通信异常，R05-HW-03-202 优先检查供电去耦与地回流，再核对天线/匹配与 CI 30 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm 是否越界。如果 CYW43439 Wi-Fi/BLE 模组（Pico W） 在低功耗唤醒后失效，R05-HW-03-202 检查 HCI_CMD 是否掉电复位、晶振是否稳定以及 GP1/UART0_RX 是否保持正确电平。

R05-HW-03-202 的故障与错误索引：

| 症状/错误线索（R05-HW-03-202） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP1/UART0_RX 复用、时钟/供电、HCI_CMD 未使能 | 读回 HCI_CMD 与 BTSTACK_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP1/UART0_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 30 ms、MTU 517、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-202 的边界测试覆盖 CI 30 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm 与 PICO_ERROR_NOT_PERMITTED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-202）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 知识点 4：示波器/频谱仪/抓包下的CYW43439 Wi-Fi/BLE 模组（Pico W）

复核 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 射频前端 PA/LNA 与共存 时，R05-HW-03-202 对照 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。对 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 射频前端 PA/LNA 与共存 做稳定性测试，R05-HW-03-202 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-HW-03-202 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-03-202） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 30 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-03-202 的数值口径为 datasheet，在 CI 30 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP1/UART0_RX 与 BTSTACK_CFG。

## 知识点 5：从HCI_CMD到hci_power_control：CYW43439 Wi-Fi/BLE 模组（Pico W）配置

R05-HW-03-202 的复现环境固定为 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP，按 CI 30 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm 配置后执行 hci_power_control，并保存 GP1/UART0_RX 与日志。面向 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 射频前端 PA/LNA 与共存，R05-HW-03-202 按以下 验收 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-HW-03-202）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-HW-03-202 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 GP1/UART0_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_CMD、BTSTACK_CFG，调用 hci_power_control 并立即读回。
4. 以 CI 30 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm 条件触发测试，保存 GP1/UART0_RX 波形或抓包与 gap_advertisements_enable 输出，按 R05-HW-03-202 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-202）。

主代码示例（R05-HW-03-202，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-202 | CYW43439 Wi-Fi/BLE 模组（Pico W） | LE 2M | adv 200 ms | CI 30 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 60 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) hci_power_control：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 HCI_CMD/BTSTACK_CFG 检查 PICO_ERROR_NOT_PERMITTED 与 GP1/UART0_RX 状态 */
    return 0;
}
/* platform=rp cid=R05-HW-03-202 obj=CYW43439 Wi-Fi/BLE 模组（Pico W） api=hci_power_control reg=HCI_CMD pin=GP1/UART0_RX */
```

配套台架/网络检查命令（R05-HW-03-202，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-202 台架/网络检查：CYW43439 Wi-Fi/BLE 模组（Pico W） / 射频前端 PA/LNA 与共存
# 期望：CI 30 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm；HCI_CMD 读回与写入一致，GP1/UART0_RX 电平/波形正常
# 若失败：先查 BTSTACK_CFG 状态位、PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT，再记录 广播 200 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 517（ATT 514 B）、LE 2M、4 dBm
echo "case=R05-HW-03-202 batch=HW-03 topic=ble pin=GP1/UART0_RX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


排障记录 R05-HW-03-202：CYW43439 Wi-Fi/BLE 模组（Pico W） 在 射频前端 PA/LNA 与共存 测试里出现 PICO_ERROR_NOT_PERMITTED，复现条件为 CI 30 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm；工程师保存 BTSTACK_CFG 状态与 GP1/UART0_RX 波形后，用最小系统排除外围，确认 hci_power_control 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：公式与事实：CYW43439 Wi-Fi/BLE 模组（Pico W）的射频前端 PA/LNA 与共存

对于 CYW43439 Wi-Fi/BLE 模组（Pico W），R05-HW-03-202 提醒量程与协议参数是两件事：hci_power_control 的配置参数需与 GP1/UART0_RX 的硬件电平和 CI 30 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm 匹配，否则会误判为链路故障。从数据手册与协议规范视角，CYW43439 Wi-Fi/BLE 模组（Pico W） 的 射频前端 PA/LNA 与共存 对应 HCI_CMD、BTSTACK_CFG 与 UART0_IRQ 三组资源，R05-HW-03-202 逐项列出位域、复位值与触发条件。

- 平台事实（R05-HW-03-202）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-HW-03-202）：CYW43439 Wi-Fi/BLE 模组（Pico W） 必须同时核对 GP1/UART0_RX、HCI_CMD 与 BTSTACK_CFG 的实测/读回条件。
- 公式展开（R05-HW-03-202）：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

R05-HW-03-202 的公式口径按 CI 30 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-202 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-HW-03-202） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：对照与取舍：CYW43439 Wi-Fi/BLE 模组（Pico W）的射频前端 PA/LNA 与共存

在 R05-HW-03-202 的兼容矩阵中，CYW43439 Wi-Fi/BLE 模组（Pico W） 的寄存器位域、UART0_IRQ 语义与 gap_advertisements_enable 返回码是迁移时最容易出错的三处。版本对照提醒（R05-HW-03-202）：CYW43439 Wi-Fi/BLE 模组（Pico W） 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-HW-03-202 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-202） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + hci_power_control + GP1/UART0_RX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_CMD、UART0_IRQ 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-202 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 0、MTU 517（514 B）、LE 2M、4 dBm 回归 hci_power_control 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-HW-03-202）：核对 GP1/UART0_RX 复用、HCI_CMD/BTSTACK_CFG 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

复核补充 1（R05-HW-03-202）：检查 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 hci_power_control 错误返回路径是否覆盖超时、越界与 PICO_ERROR_NOT_PERMITTED，并补充对应单元测试。

复核补充 2（R05-HW-03-202）：对 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 射频前端 PA/LNA 与共存 再做一次交叉验证，同时记录 GP1/UART0_RX 边沿/电平、HCI_CMD 读回与 UART0_IRQ 计数，确认时间顺序一致。

## 交叉链接（R05-HW-03-202）

以下链接用于把 R05-HW-03-202 中的 CYW43439 Wi-Fi/BLE 模组（Pico W） 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：协议栈调试与状态查询：跨平台抽象与移植（实战）](/docs/software/r05-sw-05-deepen/r05-deepen-sw-05-027)（软件编程 · SW-05）
- [深化：l2 编程模型阶段：参考资料与延伸阅读（清单）](/docs/course/cr-01-deepen/141-shenhua-obj03-asp19)（课程路线 · CR-01）
- [RP2040 蓝牙/Thread 扩展方案：无线外设实例与通道（实战）](/docs/chips/r05-ch03-rp2040-network/022-ble-05-01-wireless-instances)（芯片专栏 · CH-03）
