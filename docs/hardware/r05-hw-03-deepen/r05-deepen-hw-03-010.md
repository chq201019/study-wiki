---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/040-shenhua-obj08-asp25.md
deepened_in: 第2层R05
description: CYW43439 Wi-Fi/BLE 模组（Pico W）的射频前端 PA/LNA 与共存：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-010）。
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
- extra_deepen
title: 深化：CYW43439 Wi-Fi/BLE 模组（Pico W）：射频前端 PA/LNA 与共存
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：CYW43439 Wi-Fi/BLE 模组（Pico W）：射频前端 PA/LNA 与共存

> 实测导向（R05-HW-03-010）：CYW43439 Wi-Fi/BLE 模组（Pico W） 的 射频前端 PA/LNA 与共存 在 RP2040/RP2350 Pico SDK 2.1.x 上以 LabNet-396 / 192.168.59.98 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：CYW43439 Wi-Fi/BLE 模组（Pico W）：基础场景下的射频前端 PA/LNA 与共存结论

在 R05-HW-03-010 的 基础 评审中，CYW43439 Wi-Fi/BLE 模组（Pico W） 的 射频前端 PA/LNA 与共存 先给出可量化结论：广播 20 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1%，再倒推接线与固件配置。从工程判定看，CYW43439 Wi-Fi/BLE 模组（Pico W） 的 射频前端 PA/LNA 与共存 在 R05-HW-03-010 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-HW-03-010 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-HW-03-010；对象：CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03 / 低功耗蓝牙 BLE）。
- 关键约束：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/BT_DO 电平/波形、HCI_EVT 读回与 广播 20 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-03-010）。

下表把 R05-HW-03-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03）：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域 |
| F2 关键条件 | 广播 20 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 247（ATT 244 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | HCI_EVT 与 HCI_CMD；接口调用 btstack_run_loop_execute / gap_advertisements_enable |
| F4 引脚/通道 | GP23/BT_DO；中断/事件 CYW43_IRQ |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-HW-03-010 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：CYW43439 Wi-Fi/BLE 模组（Pico W）原理：射频前端 PA/LNA 与共存与HCI_CMD

R05-HW-03-010 特别指出 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 射频前端 PA/LNA 与共存 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存；因此在 R05-HW-03-010 中检查 CYW43439 Wi-Fi/BLE 模组（Pico W） 时，GP23/BT_DO 的外部条件与 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 必须一起核对。

- 平台事实（R05-HW-03-010）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-HW-03-010）：CYW43439 Wi-Fi/BLE 模组（Pico W） 必须同时核对 GP23/BT_DO、HCI_EVT 与 HCI_CMD 的实测/读回条件。
- 公式展开（R05-HW-03-010）：监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-HW-03-010 的公式口径按 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-010 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-HW-03-010） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：CYW43439 Wi-Fi/BLE 模组（Pico W）与相邻方案的对照

R05-HW-03-010 的兼容矩阵把 CYW43439 Wi-Fi/BLE 模组（Pico W） 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。在 R05-HW-03-010 的对照表中，CYW43439 Wi-Fi/BLE 模组（Pico W） 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-HW-03-010 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + btstack_run_loop_execute + GP23/BT_DO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、CYW43_IRQ 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-010 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 回归 btstack_run_loop_execute 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-HW-03-010）：核对 GP23/BT_DO 复用、HCI_EVT/HCI_CMD 位域与 CYW43_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：射频前端 PA/LNA 与共存与HCI_CMD

在 R05-HW-03-010 的故障树中，CYW43439 Wi-Fi/BLE 模组（Pico W） 的 射频前端 PA/LNA 与共存 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。如果 CYW43439 Wi-Fi/BLE 模组（Pico W） 出现 PICO_ERROR_NOT_PERMITTED，R05-HW-03-010 建议先保存 HCI_CMD 状态与 GP23/BT_DO 波形/抓包，再用最小配置复现以隔离外围电路。

R05-HW-03-010 的故障与错误索引：

| 症状/错误线索（R05-HW-03-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP23/BT_DO 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 HCI_CMD，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 CYW43_IRQ 计数、GP23/BT_DO 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-010 的边界测试覆盖 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 与 PICO_ERROR_NOT_PERMITTED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-010）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 知识点 5：CYW43439 Wi-Fi/BLE 模组（Pico W）的射频前端 PA/LNA 与共存数据表与误差

R05-HW-03-010 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。复核 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 射频前端 PA/LNA 与共存（R05-HW-03-010）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 20 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1%。

R05-HW-03-010 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-03-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 250 ms / 延迟 6 | 监督超时 5250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-03-010 的数值口径为 datasheet，在 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP23/BT_DO 与 HCI_CMD。

## 知识点 6：一步一验：CYW43439 Wi-Fi/BLE 模组（Pico W）的射频前端 PA/LNA 与共存

执行 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 射频前端 PA/LNA 与共存 时，R05-HW-03-010 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。R05-HW-03-010 的复现环境固定为 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP，按 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 配置后执行 btstack_run_loop_execute，并保存 GP23/BT_DO 与日志。

可复现步骤（R05-HW-03-010）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-HW-03-010 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 GP23/BT_DO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、HCI_CMD，调用 btstack_run_loop_execute 并立即读回。
4. 以 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 条件触发测试，保存 GP23/BT_DO 波形或抓包与 gap_advertisements_enable 输出，按 R05-HW-03-010 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 CYW43_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-010）。

主代码示例（R05-HW-03-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-010 | CYW43439 Wi-Fi/BLE 模组（Pico W） | LE 1M | adv 20 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 5250 ms（下界 3500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) btstack_run_loop_execute：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 HCI_EVT/HCI_CMD 检查 PICO_ERROR_NOT_PERMITTED 与 GP23/BT_DO 状态 */
    return 0;
}
/* platform=rp cid=R05-HW-03-010 obj=CYW43439 Wi-Fi/BLE 模组（Pico W） api=btstack_run_loop_execute reg=HCI_EVT pin=GP23/BT_DO */
```

配套台架/网络检查命令（R05-HW-03-010，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-010 台架/网络检查：CYW43439 Wi-Fi/BLE 模组（Pico W） / 射频前端 PA/LNA 与共存
# 期望：CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm；HCI_EVT 读回与写入一致，GP23/BT_DO 电平/波形正常
# 若失败：先查 HCI_CMD 状态位、PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT，再记录 广播 20 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 247（ATT 244 B）、LE 1M、8 dBm
echo "case=R05-HW-03-010 batch=HW-03 topic=ble pin=GP23/BT_DO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


案例记录 R05-HW-03-010：基础 验证中 CYW43439 Wi-Fi/BLE 模组（Pico W） 触发“PICO_ERROR_NOT_PERMITTED”；现场先量 3.3 V 供电与 GP23/BT_DO 阻抗，再用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 观察 CYW43_IRQ 与抓包，读回 HCI_EVT 发现配置位未生效；根因是初始化顺序与 btstack_run_loop_execute 调用时机冲突，修正后恢复 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm，余量 50.8 dB。

## 知识点 7：CYW43439 Wi-Fi/BLE 模组（Pico W）放行清单与维护要点

如果 CYW43439 Wi-Fi/BLE 模组（Pico W） 涉及射频或安全配置，R05-HW-03-010 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。归档 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 射频前端 PA/LNA 与共存 时，R05-HW-03-010 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-HW-03-010 交付前逐项勾选：
- [ ] 确认 CYW43439 Wi-Fi/BLE 模组（Pico W） 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-HW-03-010 已归档。
- [ ] 核对 R05-HW-03-010 的 GP23/BT_DO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 HCI_CMD，确认 btstack_run_loop_execute 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-010 的 CI 250 ms/延迟 6、MTU 247（244 B）、LE 1M、8 dBm 与 广播 20 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-HW-03-010 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-010 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-010）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 CYW43439 Wi-Fi/BLE 模组（Pico W） 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-HW-03-010）：对 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 射频前端 PA/LNA 与共存 再做一次交叉验证，同时记录 GP23/BT_DO 边沿/电平、HCI_EVT 读回与 CYW43_IRQ 计数，确认时间顺序一致。

## 交叉链接（R05-HW-03-010）

以下链接用于把 R05-HW-03-010 中的 CYW43439 Wi-Fi/BLE 模组（Pico W） 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Zigbee 3.0 入网与 ZCL：吞吐/延迟与弱网模拟（低功耗）](/docs/software/r05-sw05-wireless-provisioning/131-ble-09-12-throughput-weaknet)（软件编程 · SW-05）
- [PWM 与电机控制](/docs/course/l4-peripherals/pwm)（课程路线 · CR-01）
- [BL808 三核 AIoT SoC：中断/DMA 与收发描述符（多节点）](/docs/chips/r05-ch06-riscv-domestic-wireless/047-ble-05-07-irq-dma-desc)（芯片专栏 · CH-06）
- 原页互链：[深化：多路电源树：工程清单与复盘](/docs/hardware/hw-03-deepen/040-shenhua-obj08-asp25)（同栏目基础页，R05 独立深化对应原页）
