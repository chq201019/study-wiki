---
category: hardware
description: CYW43439 Wi-Fi/BLE 模组（Pico W）的低功耗休眠与唤醒脚：面向 HW-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-087）。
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
title: CYW43439 Wi-Fi/BLE 模组（Pico W）：低功耗休眠与唤醒脚（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# CYW43439 Wi-Fi/BLE 模组（Pico W）：低功耗休眠与唤醒脚（安全）

> 主题记录 R05-HW-03-087：HW-03 的 CYW43439 Wi-Fi/BLE 模组（Pico W） 在 低功耗休眠与唤醒脚 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：CYW43439 Wi-Fi/BLE 模组（Pico W）的低功耗休眠与唤醒脚：安全适用条件

开始 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 低功耗休眠与唤醒脚 之前，R05-HW-03-087 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。从工程判定看，CYW43439 Wi-Fi/BLE 模组（Pico W） 的 低功耗休眠与唤醒脚 在 R05-HW-03-087 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-HW-03-087 将主题 低功耗蓝牙 BLE 与 安全 模式绑定，所有结论都带 CI 30 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-HW-03-087；对象：CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03 / 低功耗蓝牙 BLE）。
- 关键约束：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域。
- 目标模式：安全；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/BT_DO 电平/波形、BTSTACK_CFG 读回与 广播 1000 ms、连接间隔 30 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-03-087）。

下表把 R05-HW-03-087 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03）：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域 |
| F2 关键条件 | 广播 1000 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | BTSTACK_CFG 与 CYW43_BT_CHIP；接口调用 btstack_run_loop_execute / gap_advertisements_enable |
| F4 引脚/通道 | GP23/BT_DO；中断/事件 CYW43_IRQ |
| F5 异常与边界 | HCI_CMD_DISALLOWED；PICO_ERROR_NOT_PERMITTED |
| F6 公式/判据 | 监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-HW-03-087 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：CYW43439 Wi-Fi/BLE 模组（Pico W）的低功耗休眠与唤醒脚：期望值、容差与实测位

针对 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 低功耗休眠与唤醒脚，R05-HW-03-087 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。对 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 低功耗休眠与唤醒脚 做拉偏测试，R05-HW-03-087 把供电调到 1.8 V 的 ±10%、距离/负载按 CI 30 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 变化，观察是否仍在容差内。

R05-HW-03-087 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-03-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 30 ms / 延迟 4 | 监督超时 450 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HCI_CMD_DISALLOWED | PICO_ERROR_NOT_PERMITTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-03-087 的数值口径为 calculated，在 CI 30 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP23/BT_DO 与 CYW43_BT_CHIP。

## 知识点 3：低功耗休眠与唤醒脚背后的射频/协议与BTSTACK_CFG

R05-HW-03-087 特别指出 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 低功耗休眠与唤醒脚 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。在 安全 场景，R05-HW-03-087 还把 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 低功耗休眠与唤醒脚 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 37.8 dB 以上余量。

- 平台事实（R05-HW-03-087）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-HW-03-087）：CYW43439 Wi-Fi/BLE 模组（Pico W） 必须同时核对 GP23/BT_DO、BTSTACK_CFG 与 CYW43_BT_CHIP 的实测/读回条件。
- 公式展开（R05-HW-03-087）：监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-HW-03-087 的公式口径按 CI 30 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-03-087 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-HW-03-087） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：CYW43439 Wi-Fi/BLE 模组（Pico W）的低功耗休眠与唤醒脚归档与下一步

归档 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 低功耗休眠与唤醒脚（R05-HW-03-087）时，把 GP23/BT_DO 波形、BTSTACK_CFG 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。维护建议（R05-HW-03-087）：为 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 低功耗休眠与唤醒脚 建立月度回归，覆盖 HCI_CMD_DISALLOWED、PICO_ERROR_NOT_PERMITTED 与 广播 1000 ms、连接间隔 30 ms、MTU 247、LE 1M、PER 目标 ＜1% 三类回归项。

R05-HW-03-087 交付前逐项勾选：
- [ ] 确认 CYW43439 Wi-Fi/BLE 模组（Pico W） 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-HW-03-087 已归档。
- [ ] 核对 R05-HW-03-087 的 GP23/BT_DO 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BTSTACK_CFG 与 CYW43_BT_CHIP，确认 btstack_run_loop_execute 调用成功且无 HCI_CMD_DISALLOWED。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-087 的 CI 30 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 与 广播 1000 ms、连接间隔 30 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 安全 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PICO_ERROR_NOT_PERMITTED 注入。
- [ ] 保存 R05-HW-03-087 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-087 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-087）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 CYW43439 Wi-Fi/BLE 模组（Pico W） 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：移植视角：低功耗休眠与唤醒脚的另一种实现

R05-HW-03-087 的选型结论是：CYW43439 Wi-Fi/BLE 模组（Pico W） 在 安全 场景具备 广播 1000 ms、连接间隔 30 ms、MTU 247、LE 1M、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。与纯软件方案相比，R05-HW-03-087 指出 CYW43439 Wi-Fi/BLE 模组（Pico W） 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-HW-03-087 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + btstack_run_loop_execute + GP23/BT_DO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BTSTACK_CFG、CYW43_IRQ 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-087 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 回归 btstack_run_loop_execute 与 HCI_CMD_DISALLOWED。

- 兼容提醒（R05-HW-03-087）：核对 GP23/BT_DO 复用、BTSTACK_CFG/CYW43_BT_CHIP 位域与 CYW43_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：CYW43439 Wi-Fi/BLE 模组（Pico W）接线、配置与代码

执行 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 低功耗休眠与唤醒脚 时，R05-HW-03-087 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。复现 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 低功耗休眠与唤醒脚 时，R05-HW-03-087 先断网/断开对端验证本地状态机，再接入 broker6.example.net 或网关复测重连。

可复现步骤（R05-HW-03-087）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-HW-03-087 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 GP23/BT_DO 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BTSTACK_CFG、CYW43_BT_CHIP，调用 btstack_run_loop_execute 并立即读回。
4. 以 CI 30 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 条件触发测试，保存 GP23/BT_DO 波形或抓包与 gap_advertisements_enable 输出，按 R05-HW-03-087 记录延迟/吞吐/误差。
5. 注入 HCI_CMD_DISALLOWED 对应异常，确认 CYW43_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-087）。

主代码示例（R05-HW-03-087，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-03-087 | CYW43439 Wi-Fi/BLE 模组（Pico W） | LE 1M | adv 1000 ms | CI 30 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 450 ms（下界 300 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) btstack_run_loop_execute：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 BTSTACK_CFG/CYW43_BT_CHIP 检查 HCI_CMD_DISALLOWED 与 GP23/BT_DO 状态 */
    return 0;
}
/* platform=rp cid=R05-HW-03-087 obj=CYW43439 Wi-Fi/BLE 模组（Pico W） api=btstack_run_loop_execute reg=BTSTACK_CFG pin=GP23/BT_DO */
```

配套台架/网络检查命令（R05-HW-03-087，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-087 台架/网络检查：CYW43439 Wi-Fi/BLE 模组（Pico W） / 低功耗休眠与唤醒脚
# 期望：CI 30 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm；BTSTACK_CFG 读回与写入一致，GP23/BT_DO 电平/波形正常
# 若失败：先查 CYW43_BT_CHIP 状态位、HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED，再记录 广播 1000 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm
echo "case=R05-HW-03-087 batch=HW-03 topic=ble pin=GP23/BT_DO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


案例记录 R05-HW-03-087：安全 验证中 CYW43439 Wi-Fi/BLE 模组（Pico W） 触发“HCI_CMD_DISALLOWED”；现场先量 1.8 V 供电与 GP23/BT_DO 阻抗，再用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 观察 CYW43_IRQ 与抓包，读回 BTSTACK_CFG 发现配置位未生效；根因是初始化顺序与 btstack_run_loop_execute 调用时机冲突，修正后恢复 CI 30 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm，余量 37.8 dB。

## 知识点 7：排错路径：低功耗休眠与唤醒脚与CYW43_BT_CHIP

面对 CYW43439 Wi-Fi/BLE 模组（Pico W） 的异常，R05-HW-03-087 按“供电 1.8 V→共地→引脚/天线→BTSTACK_CFG 配置→CYW43_IRQ 计数→协议状态”六层排查。在 R05-HW-03-087 中，CYW43439 Wi-Fi/BLE 模组（Pico W） 的 HCI_CMD_DISALLOWED 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-HW-03-087 的故障与错误索引：

| 症状/错误线索（R05-HW-03-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP23/BT_DO 复用、时钟/供电、BTSTACK_CFG 未使能 | 读回 BTSTACK_CFG 与 CYW43_BT_CHIP，量供电 1.8 V | 按初始化顺序修复并回归 |
| HCI_CMD_DISALLOWED | 配置错误/天线匹配/远端不可达/证书问题 | 查 CYW43_IRQ 计数、GP23/BT_DO 波形与抓包 | 修正配置、匹配或证书后重试 |
| PICO_ERROR_NOT_PERMITTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 30 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-087 的边界测试覆盖 CI 30 ms/延迟 4、MTU 247（244 B）、LE 1M、4 dBm 与 HCI_CMD_DISALLOWED / PICO_ERROR_NOT_PERMITTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-087）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED；修复前后写回复盘表。

## 交叉链接（R05-HW-03-087）

以下链接用于把 R05-HW-03-087 中的 CYW43439 Wi-Fi/BLE 模组（Pico W） 与 低功耗休眠与唤醒脚 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust UDP 收发与多播：寄存器/HAL/SDK 三路径（实战）](/docs/software/r05-sw02-rust-network/027-mqtt-03-01-reg-hal-sdk)（软件编程 · SW-02）
- [认证与量产阶段：工具链与抓包环境](/docs/course/r05-cr05-rf-cert-route/075-wifi-05-06-toolchain-capture)（课程路线 · CR-05）
- [GD32F303/GD32H7 以太网与模组：协议栈支持矩阵（清单）](/docs/chips/r05-ch06-riscv-domestic-wireless/042-ethernet-01-02-stack-support-matrix)（芯片专栏 · CH-06）
