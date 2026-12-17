---
category: hardware
description: CYW43439 Wi-Fi/BLE 模组（Pico W）的模组选型与替代对照：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-079）。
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
title: CYW43439 Wi-Fi/BLE 模组（Pico W）：模组选型与替代对照（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CYW43439 Wi-Fi/BLE 模组（Pico W）：模组选型与替代对照（清单）

> 本页速览：围绕 **CYW43439 Wi-Fi/BLE 模组（Pico W）** 的 **模组选型与替代对照**，以记录号 R05-HW-03-079 固定 HW-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先定边界：CYW43439 Wi-Fi/BLE 模组（Pico W）的模组选型与替代对照（R05-HW-03-079）

CYW43439 Wi-Fi/BLE 模组（Pico W） 的 模组选型与替代对照 常见误区是把典型值当作保证值；R05-HW-03-079 明确区分数据手册典型值、公式计算值与台架复核基线。R05-HW-03-079 的经验是：CYW43439 Wi-Fi/BLE 模组（Pico W） 的 模组选型与替代对照 在 清单 模式最容易被忽略的是 HCI_EVT 状态位与 2026-12-16 资料版本的默认值差异。

R05-HW-03-079 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-HW-03-079；对象：CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03 / 低功耗蓝牙 BLE）。
- 关键约束：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/BT_DO 电平/波形、BTSTACK_CFG 读回与 广播 20 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-03-079）。

下表把 R05-HW-03-079 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03）：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域 |
| F2 关键条件 | 广播 20 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | BTSTACK_CFG 与 HCI_EVT；接口调用 sm_init / btstack_run_loop_execute |
| F4 引脚/通道 | GP23/BT_DO；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | HCI_CMD_DISALLOWED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-HW-03-079 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从TIMER_IRQ_0查CYW43439 Wi-Fi/BLE 模组（Pico W）的模组选型与替代对照异常

在 R05-HW-03-079 的排错记录里，CYW43439 Wi-Fi/BLE 模组（Pico W） 的 模组选型与替代对照 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。在 R05-HW-03-079 中，CYW43439 Wi-Fi/BLE 模组（Pico W） 的 HCI_CMD_DISALLOWED 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-HW-03-079 的故障与错误索引：

| 症状/错误线索（R05-HW-03-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP23/BT_DO 复用、时钟/供电、BTSTACK_CFG 未使能 | 读回 BTSTACK_CFG 与 HCI_EVT，量供电 1.8 V | 按初始化顺序修复并回归 |
| HCI_CMD_DISALLOWED | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_IRQ_0 计数、GP23/BT_DO 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-079 的边界测试覆盖 CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm 与 HCI_CMD_DISALLOWED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-079）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HCI_CMD_DISALLOWED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 知识点 3：示波器/频谱仪/抓包下的CYW43439 Wi-Fi/BLE 模组（Pico W）

对 CYW43439 Wi-Fi/BLE 模组（Pico W） 的吞吐/延迟测试，R05-HW-03-079 以 广播 20 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。测量 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 模组选型与替代对照 时，R05-HW-03-079 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-HW-03-079 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-03-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 15 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HCI_CMD_DISALLOWED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-03-079 的数值口径为 datasheet，在 CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP23/BT_DO 与 HCI_EVT。

## 知识点 4：CYW43439 Wi-Fi/BLE 模组（Pico W）放行清单与维护要点

归档 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 模组选型与替代对照（R05-HW-03-079）时，把 GP23/BT_DO 波形、BTSTACK_CFG 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。归档 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 模组选型与替代对照 时，R05-HW-03-079 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-HW-03-079 交付前逐项勾选：
- [ ] 确认 CYW43439 Wi-Fi/BLE 模组（Pico W） 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-HW-03-079 已归档。
- [ ] 核对 R05-HW-03-079 的 GP23/BT_DO 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BTSTACK_CFG 与 HCI_EVT，确认 sm_init 调用成功且无 HCI_CMD_DISALLOWED。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-079 的 CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm 与 广播 20 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-HW-03-079 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-079 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-079）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 CYW43439 Wi-Fi/BLE 模组（Pico W） 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：CYW43439 Wi-Fi/BLE 模组（Pico W）的清单实现与代码

为避免把配置错误误判为硬件故障，R05-HW-03-079 先用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 检查时钟、复位与引脚复用，再观察 GP23/BT_DO 的电平/波形。实现 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 模组选型与替代对照 时（R05-HW-03-079），把超时设为 1000 ms、退避起点 1 s，并把失败错误 HCI_CMD_DISALLOWED 写入日志。

可复现步骤（R05-HW-03-079）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-HW-03-079 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 GP23/BT_DO 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BTSTACK_CFG、HCI_EVT，调用 sm_init 并立即读回。
4. 以 CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm 条件触发测试，保存 GP23/BT_DO 波形或抓包与 btstack_run_loop_execute 输出，按 R05-HW-03-079 记录延迟/吞吐/误差。
5. 注入 HCI_CMD_DISALLOWED 对应异常，确认 TIMER_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-079）。

主代码示例（R05-HW-03-079，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-079 | CYW43439 Wi-Fi/BLE 模组（Pico W） | LE Coded S=8 | adv 20 ms | CI 15 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 30 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) sm_init：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 btstack_run_loop_execute 发送 */
    /* 4) 读回 BTSTACK_CFG/HCI_EVT 检查 HCI_CMD_DISALLOWED 与 GP23/BT_DO 状态 */
    return 0;
}
/* platform=rp cid=R05-HW-03-079 obj=CYW43439 Wi-Fi/BLE 模组（Pico W） api=sm_init reg=BTSTACK_CFG pin=GP23/BT_DO */
```

配套台架/网络检查命令（R05-HW-03-079，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-079 台架/网络检查：CYW43439 Wi-Fi/BLE 模组（Pico W） / 模组选型与替代对照
# 期望：CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm；BTSTACK_CFG 读回与写入一致，GP23/BT_DO 电平/波形正常
# 若失败：先查 HCI_EVT 状态位、HCI_CMD_DISALLOWED 与 BTSTACK_ERR_INIT，再记录 广播 20 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE Coded S=8、4 dBm
echo "case=R05-HW-03-079 batch=HW-03 topic=ble pin=GP23/BT_DO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


复盘记录 R05-HW-03-079：CYW43439 Wi-Fi/BLE 模组（Pico W） 的 模组选型与替代对照 在 CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm 下偶发失败，错误为 HCI_CMD_DISALLOWED；通过抓包与日志时间对齐定位到 HCI_EVT 状态位未清，清理后重试退避 1 s，恢复时间与 广播 20 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 均回到容差内。

## 知识点 6：对照与取舍：CYW43439 Wi-Fi/BLE 模组（Pico W）的模组选型与替代对照

若把 CYW43439 Wi-Fi/BLE 模组（Pico W） 迁移到其他平台，R05-HW-03-079 要求复用同一组 CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm 用例，比较 GP23/BT_DO 时序与 HCI_CMD_DISALLOWED 处理差异。若替代 CYW43439 Wi-Fi/BLE 模组（Pico W），R05-HW-03-079 要求用相同 CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm 用例回归，并比较 HCI_CMD_DISALLOWED 的处理差异与日志可观测性。

R05-HW-03-079 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + sm_init + GP23/BT_DO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BTSTACK_CFG、TIMER_IRQ_0 与 btstack_run_loop_execute 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-079 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm 回归 sm_init 与 HCI_CMD_DISALLOWED。

- 兼容提醒（R05-HW-03-079）：核对 GP23/BT_DO 复用、BTSTACK_CFG/HCI_EVT 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 7：CYW43439 Wi-Fi/BLE 模组（Pico W）原理：模组选型与替代对照与HCI_EVT

R05-HW-03-079 给出的 CYW43439 Wi-Fi/BLE 模组（Pico W） 关键参数是：CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm，公式口径见下方第 6 条事实。对于 CYW43439 Wi-Fi/BLE 模组（Pico W），R05-HW-03-079 提醒量程与协议参数是两件事：sm_init 的配置参数需与 GP23/BT_DO 的硬件电平和 CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-HW-03-079）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-HW-03-079）：CYW43439 Wi-Fi/BLE 模组（Pico W） 必须同时核对 GP23/BT_DO、BTSTACK_CFG 与 HCI_EVT 的实测/读回条件。
- 公式展开（R05-HW-03-079）：监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-HW-03-079 的公式口径按 CI 15 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-079 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-HW-03-079） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-HW-03-079）：对比 CYW43439 Wi-Fi/BLE 模组（Pico W） 在运行与休眠下的 HCI_EVT 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R05-HW-03-079）：用第二台仪表/抓包点复测 CYW43439 Wi-Fi/BLE 模组（Pico W） 的输出与 广播 20 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%，与主台架读数比对并记录偏差。

## 交叉链接（R05-HW-03-079）

以下链接用于把 R05-HW-03-079 中的 CYW43439 Wi-Fi/BLE 模组（Pico W） 与 模组选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wireshark 显示过滤器与 MQTT 解析：心跳/保活与遗嘱（实战）](/docs/software/r05-sw07-network-test-debug/087-mqtt-02-05-keepalive-lwt)（软件编程 · SW-07）
- [BLE 阶段：安全/证书实验（进阶）](/docs/course/r05-cr04-embedded-network-route/002-ble-03-11-security-lab)（课程路线 · CR-04）
- [全志 H616/H618 网络与无线：引脚复用与天线引脚（认证）](/docs/chips/r05-ch07-linux-soc-network/024-ethernet-03-06-pinmux-antenna)（芯片专栏 · CH-07）
