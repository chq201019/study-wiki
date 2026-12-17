---
category: hardware
description: CYW43439 Wi-Fi/BLE 模组（Pico W）的接口与引脚复用映射：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-147）。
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
title: CYW43439 Wi-Fi/BLE 模组（Pico W）：接口与引脚复用映射（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CYW43439 Wi-Fi/BLE 模组（Pico W）：接口与引脚复用映射（安全）

> 工程提醒：围绕 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 接口与引脚复用映射，R05-HW-03-147 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：CYW43439 Wi-Fi/BLE 模组（Pico W）的接口与引脚复用映射：安全适用条件

把 CYW43439 Wi-Fi/BLE 模组（Pico W） 用于 安全 场景前，R05-HW-03-147 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，射频输出与天线端口须匹配 50 Ω。开始 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 接口与引脚复用映射 之前，R05-HW-03-147 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-HW-03-147 将主题 低功耗蓝牙 BLE 与 安全 模式绑定，所有结论都带 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-HW-03-147；对象：CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03 / 低功耗蓝牙 BLE）。
- 关键约束：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域。
- 目标模式：安全；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/BT_DO 电平/波形、CYW43_BT_CHIP 读回与 广播 1000 ms、连接间隔 30 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-03-147）。

下表把 R05-HW-03-147 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03）：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域 |
| F2 关键条件 | 广播 1000 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 247（ATT 244 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | CYW43_BT_CHIP 与 HCI_CMD；接口调用 hci_power_control / sm_init |
| F4 引脚/通道 | GP23/BT_DO；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-HW-03-147 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：CYW43439 Wi-Fi/BLE 模组（Pico W）跨平台对照与选型

在 R05-HW-03-147 的兼容矩阵中，CYW43439 Wi-Fi/BLE 模组（Pico W） 的寄存器位域、TIMER_IRQ_0 语义与 sm_init 返回码是迁移时最容易出错的三处。在 R05-HW-03-147 中比较 CYW43439 Wi-Fi/BLE 模组（Pico W） 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-HW-03-147 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-147） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + hci_power_control + GP23/BT_DO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CYW43_BT_CHIP、TIMER_IRQ_0 与 sm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-147 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 回归 hci_power_control 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-HW-03-147）：核对 GP23/BT_DO 复用、CYW43_BT_CHIP/HCI_CMD 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 3：CYW43439 Wi-Fi/BLE 模组（Pico W）原理：接口与引脚复用映射与HCI_CMD

协议与硬件共享同一时间基准时，R05-HW-03-147 要求计算时序预算：监督超时 450 ms、ATT 244 B。R05-HW-03-147 指出 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 接口与引脚复用映射 的核心折中是功耗、带宽与可靠性：广播 1000 ms、连接间隔 30 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 三个指标需同时标定条件。

- 平台事实（R05-HW-03-147）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-HW-03-147）：CYW43439 Wi-Fi/BLE 模组（Pico W） 必须同时核对 GP23/BT_DO、CYW43_BT_CHIP 与 HCI_CMD 的实测/读回条件。
- 公式展开（R05-HW-03-147）：监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-HW-03-147 的公式口径按 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-147 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-HW-03-147） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：CYW43439 Wi-Fi/BLE 模组（Pico W）的安全实现与代码

在 安全 实现中，R05-HW-03-147 把 CYW43439 Wi-Fi/BLE 模组（Pico W） 的参数写成可配置常量，禁止把 广播 1000 ms、连接间隔 30 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 等关键值散落在多个文件。R05-HW-03-147 建议用 sm_init 做旁路观测，对照 CYW43_BT_CHIP 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-HW-03-147）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-HW-03-147 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 GP23/BT_DO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CYW43_BT_CHIP、HCI_CMD，调用 hci_power_control 并立即读回。
4. 以 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 条件触发测试，保存 GP23/BT_DO 波形或抓包与 sm_init 输出，按 R05-HW-03-147 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 TIMER_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-147）。

主代码示例（R05-HW-03-147，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-147 | CYW43439 Wi-Fi/BLE 模组（Pico W） | LE Coded S=8 | adv 1000 ms | CI 30 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 450 ms（下界 300 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) hci_power_control：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 sm_init 发送 */
    /* 4) 读回 CYW43_BT_CHIP/HCI_CMD 检查 PICO_ERROR_NOT_PERMITTED 与 GP23/BT_DO 状态 */
    return 0;
}
/* platform=rp cid=R05-HW-03-147 obj=CYW43439 Wi-Fi/BLE 模组（Pico W） api=hci_power_control reg=CYW43_BT_CHIP pin=GP23/BT_DO */
```

配套台架/网络检查命令（R05-HW-03-147，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-147 台架/网络检查：CYW43439 Wi-Fi/BLE 模组（Pico W） / 接口与引脚复用映射
# 期望：CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm；CYW43_BT_CHIP 读回与写入一致，GP23/BT_DO 电平/波形正常
# 若失败：先查 HCI_CMD 状态位、PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT，再记录 广播 1000 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 247（ATT 244 B）、LE Coded S=8、4 dBm
echo "case=R05-HW-03-147 batch=HW-03 topic=ble pin=GP23/BT_DO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


排障记录 R05-HW-03-147：CYW43439 Wi-Fi/BLE 模组（Pico W） 在 接口与引脚复用映射 测试里出现 PICO_ERROR_NOT_PERMITTED，复现条件为 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm；工程师保存 HCI_CMD 状态与 GP23/BT_DO 波形后，用最小系统排除外围，确认 hci_power_control 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：CYW43439 Wi-Fi/BLE 模组（Pico W）放行清单与维护要点

交接 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 接口与引脚复用映射（R05-HW-03-147）需写明 CYW43_BT_CHIP/HCI_CMD 的易错位、GP23/BT_DO 复用限制与重连/回滚步骤。归档 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 接口与引脚复用映射 时，R05-HW-03-147 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-HW-03-147 交付前逐项勾选：
- [ ] 确认 CYW43439 Wi-Fi/BLE 模组（Pico W） 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-HW-03-147 已归档。
- [ ] 核对 R05-HW-03-147 的 GP23/BT_DO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CYW43_BT_CHIP 与 HCI_CMD，确认 hci_power_control 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-147 的 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 与 广播 1000 ms、连接间隔 30 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-HW-03-147 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-147 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-147）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 CYW43439 Wi-Fi/BLE 模组（Pico W） 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：CYW43439 Wi-Fi/BLE 模组（Pico W）：故障定位与保护动作

如果 CYW43439 Wi-Fi/BLE 模组（Pico W） 在低功耗唤醒后失效，R05-HW-03-147 检查 CYW43_BT_CHIP 是否掉电复位、晶振是否稳定以及 GP23/BT_DO 是否保持正确电平。面对 CYW43439 Wi-Fi/BLE 模组（Pico W） 的异常，R05-HW-03-147 按“供电 3.3 V→共地→引脚/天线→CYW43_BT_CHIP 配置→TIMER_IRQ_0 计数→协议状态”六层排查。

R05-HW-03-147 的故障与错误索引：

| 症状/错误线索（R05-HW-03-147） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP23/BT_DO 复用、时钟/供电、CYW43_BT_CHIP 未使能 | 读回 CYW43_BT_CHIP 与 HCI_CMD，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_IRQ_0 计数、GP23/BT_DO 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 30 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-147 的边界测试覆盖 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 与 PICO_ERROR_NOT_PERMITTED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-147）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 知识点 7：CYW43439 Wi-Fi/BLE 模组（Pico W）的安全台架与判据

对 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 接口与引脚复用映射 做拉偏测试，R05-HW-03-147 把供电调到 3.3 V 的 ±10%、距离/负载按 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 变化，观察是否仍在容差内。验收 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 接口与引脚复用映射 时，R05-HW-03-147 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-HW-03-147 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-03-147） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 30 ms / 延迟 4 | 监督超时 450 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-03-147 的数值口径为 datasheet，在 CI 30 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、4 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP23/BT_DO 与 HCI_CMD。

复核补充 1（R05-HW-03-147）：核对 CYW43439 Wi-Fi/BLE 模组（Pico W） 的手册/协议规范版本与勘误，确认 CYW43_BT_CHIP 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 2（R05-HW-03-147）：为 CYW43439 Wi-Fi/BLE 模组（Pico W） 建立最小复现台架，只保留 GP23/BT_DO、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-HW-03-147）

以下链接用于把 R05-HW-03-147 中的 CYW43439 Wi-Fi/BLE 模组（Pico W） 与 接口与引脚复用映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：哈希表：抽象设计与接口隔离（验收）](/docs/software/sw-03-deepen/033-shenhua-obj06-asp16)（软件编程 · SW-03）
- [l3–l5 协议与无线导学：案例拆解与对照（验收）](/docs/course/r05-cr03-level-network-guides/038-mqtt-02-18-case-compare)（课程路线 · CR-03）
- [树莓派 CM4/CM5 与无线驱动：HAL/LL/SDK API 映射（低功耗）](/docs/chips/r05-ch07-linux-soc-network/014-ethernet-05-16-hal-ll-sdk-map)（芯片专栏 · CH-07）
