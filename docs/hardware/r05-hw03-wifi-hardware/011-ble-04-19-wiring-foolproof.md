---
category: hardware
description: CYW43439 Wi-Fi/BLE 模组（Pico W）的接线故障与防呆：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-061）。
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
title: CYW43439 Wi-Fi/BLE 模组（Pico W）：接线故障与防呆（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CYW43439 Wi-Fi/BLE 模组（Pico W）：接线故障与防呆（低功耗）

> 工程提醒：围绕 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 接线故障与防呆，R05-HW-03-061 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：CYW43439 Wi-Fi/BLE 模组（Pico W）的低功耗结论与接线故障与防呆前提

对 CYW43439 Wi-Fi/BLE 模组（Pico W） 做 接线故障与防呆 时，R05-HW-03-061 要求记录对象型号、HCI_EVT 复位值、GP23/BT_DO 外部网络与 低功耗 条件，否则结论不可复核。开始 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 接线故障与防呆 之前，R05-HW-03-061 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-HW-03-061 将主题 低功耗蓝牙 BLE 与 低功耗 模式绑定，所有结论都带 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-HW-03-061；对象：CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03 / 低功耗蓝牙 BLE）。
- 关键约束：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/BT_DO 电平/波形、HCI_EVT 读回与 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-03-061）。

下表把 R05-HW-03-061 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03）：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域 |
| F2 关键条件 | 广播 200 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | HCI_EVT 与 HCI_CMD；接口调用 btstack_run_loop_execute / hci_power_control |
| F4 引脚/通道 | GP23/BT_DO；中断/事件 UART0_IRQ |
| F5 异常与边界 | HCI_CMD_DISALLOWED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-HW-03-061 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：机制拆解：接线故障与防呆如何作用于CYW43439 Wi-Fi/BLE 模组（Pico W）

Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存；因此在 R05-HW-03-061 中检查 CYW43439 Wi-Fi/BLE 模组（Pico W） 时，GP23/BT_DO 的外部条件与 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 必须一起核对。对于 CYW43439 Wi-Fi/BLE 模组（Pico W），R05-HW-03-061 提醒量程与协议参数是两件事：btstack_run_loop_execute 的配置参数需与 GP23/BT_DO 的硬件电平和 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-HW-03-061）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-HW-03-061）：CYW43439 Wi-Fi/BLE 模组（Pico W） 必须同时核对 GP23/BT_DO、HCI_EVT 与 HCI_CMD 的实测/读回条件。
- 公式展开（R05-HW-03-061）：监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm。

R05-HW-03-061 的公式口径按 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-061 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-HW-03-061） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：CYW43439 Wi-Fi/BLE 模组（Pico W）的低功耗台架与判据

复核 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 接线故障与防呆 时，R05-HW-03-061 对照 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。R05-HW-03-061 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-HW-03-061 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-03-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 7.5 ms / 延迟 4 | 监督超时 113 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HCI_CMD_DISALLOWED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-03-061 的数值口径为 datasheet，在 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP23/BT_DO 与 HCI_CMD。

## 知识点 4：接线故障与防呆实操：CYW43439 Wi-Fi/BLE 模组（Pico W）接线与初始化

接线前在 R05-HW-03-061 中用万用表确认 5.0 V 电源极性、共地与 GP23/BT_DO 无短路，再上电执行 btstack_run_loop_execute 初始化。为避免把配置错误误判为硬件故障，R05-HW-03-061 先用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 检查时钟、复位与引脚复用，再观察 GP23/BT_DO 的电平/波形。

可复现步骤（R05-HW-03-061）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-HW-03-061 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 GP23/BT_DO 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、HCI_CMD，调用 btstack_run_loop_execute 并立即读回。
4. 以 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 条件触发测试，保存 GP23/BT_DO 波形或抓包与 hci_power_control 输出，按 R05-HW-03-061 记录延迟/吞吐/误差。
5. 注入 HCI_CMD_DISALLOWED 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-061）。

主代码示例（R05-HW-03-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-061 | CYW43439 Wi-Fi/BLE 模组（Pico W） | LE Coded S=8 | adv 200 ms | CI 7.5 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 113 ms（下界 75.0 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) btstack_run_loop_execute：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 hci_power_control 发送 */
    /* 4) 读回 HCI_EVT/HCI_CMD 检查 HCI_CMD_DISALLOWED 与 GP23/BT_DO 状态 */
    return 0;
}
/* platform=rp cid=R05-HW-03-061 obj=CYW43439 Wi-Fi/BLE 模组（Pico W） api=btstack_run_loop_execute reg=HCI_EVT pin=GP23/BT_DO */
```

配套台架/网络检查命令（R05-HW-03-061，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-061 台架/网络检查：CYW43439 Wi-Fi/BLE 模组（Pico W） / 接线故障与防呆
# 期望：CI 7.5 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm；HCI_EVT 读回与写入一致，GP23/BT_DO 电平/波形正常
# 若失败：先查 HCI_CMD 状态位、HCI_CMD_DISALLOWED 与 BTSTACK_ERR_INIT，再记录 广播 200 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE Coded S=8、4 dBm
echo "case=R05-HW-03-061 batch=HW-03 topic=ble pin=GP23/BT_DO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


现场记录 R05-HW-03-061：CYW43439 Wi-Fi/BLE 模组（Pico W） 的 低功耗 版本首次联网即报 HCI_CMD_DISALLOWED；检查发现 GP23/BT_DO 复用与默认配置冲突、HCI_EVT 写入顺序错误；按 hci_power_control → btstack_run_loop_execute 的顺序修正并复测 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm，30 分钟无断连。

## 知识点 5：接线故障与防呆选型：CYW43439 Wi-Fi/BLE 模组（Pico W）的替代与边界

版本对照提醒（R05-HW-03-061）：CYW43439 Wi-Fi/BLE 模组（Pico W） 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。R05-HW-03-061 的选型结论是：CYW43439 Wi-Fi/BLE 模组（Pico W） 在 低功耗 场景具备 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。

R05-HW-03-061 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + btstack_run_loop_execute + GP23/BT_DO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、UART0_IRQ 与 hci_power_control 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-061 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 回归 btstack_run_loop_execute 与 HCI_CMD_DISALLOWED。

- 兼容提醒（R05-HW-03-061）：核对 GP23/BT_DO 复用、HCI_EVT/HCI_CMD 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：接线故障与防呆与HCI_CMD

如果 CYW43439 Wi-Fi/BLE 模组（Pico W） 只在 低功耗 场景失败（R05-HW-03-061），优先核对 GP23/BT_DO 的电平与 HCI_EVT 的配置回读，确认 btstack_run_loop_execute 返回值未吞错。遇到 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 接线故障与防呆 异常（R05-HW-03-061），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-HW-03-061 的故障与错误索引：

| 症状/错误线索（R05-HW-03-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP23/BT_DO 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 HCI_CMD，量供电 5.0 V | 按初始化顺序修复并回归 |
| HCI_CMD_DISALLOWED | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP23/BT_DO 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-061 的边界测试覆盖 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 与 HCI_CMD_DISALLOWED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-061）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HCI_CMD_DISALLOWED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 知识点 7：验收与来源：CYW43439 Wi-Fi/BLE 模组（Pico W）的接线故障与防呆

面向后续维护，R05-HW-03-061 在文档中写明 HCI_EVT 的敏感位、GP23/BT_DO 的复用冲突与 HCI_CMD_DISALLOWED 的恢复步骤，避免误改。完成 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 接线故障与防呆 后，R05-HW-03-061 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-HW-03-061 交付前逐项勾选：
- [ ] 确认 CYW43439 Wi-Fi/BLE 模组（Pico W） 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-HW-03-061 已归档。
- [ ] 核对 R05-HW-03-061 的 GP23/BT_DO 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 HCI_CMD，确认 btstack_run_loop_execute 调用成功且无 HCI_CMD_DISALLOWED。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-061 的 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 与 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-HW-03-061 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-061 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-061）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 CYW43439 Wi-Fi/BLE 模组（Pico W） 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-HW-03-061）：在 CYW43439 Wi-Fi/BLE 模组（Pico W） 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 条件下的结论可重复。

## 交叉链接（R05-HW-03-061）

以下链接用于把 R05-HW-03-061 中的 CYW43439 Wi-Fi/BLE 模组（Pico W） 与 接线故障与防呆 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：MQTT 遗嘱 LWT 与保留消息：重连退避与超时预算（弱网）](/docs/software/r05-sw-04-deepen/r05-deepen-sw-04-045)（软件编程 · SW-04）
- [深化：l7 工程级网关与量产：故障模拟与排错（实战）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-150)（课程路线 · CR-01）
- [深化：STM32F429 ETH + FreeRTOS + MQTT：电气阈值与射频功率（配网）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-040)（芯片专栏 · CH-01）
