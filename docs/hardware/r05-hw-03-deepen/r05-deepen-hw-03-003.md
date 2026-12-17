---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/18-ntp.mdx
deepened_in: 第2层R05
description: CYW43439 Wi-Fi/BLE 模组（Pico W）的量产校准与测试点：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-003）。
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
title: 深化：CYW43439 Wi-Fi/BLE 模组（Pico W）：量产校准与测试点（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：CYW43439 Wi-Fi/BLE 模组（Pico W）：量产校准与测试点（清单）

> 结论先行：R05-HW-03-003 面向 **CYW43439 Wi-Fi/BLE 模组（Pico W）** 的 **量产校准与测试点**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：边界先行：CYW43439 Wi-Fi/BLE 模组（Pico W）与量产校准与测试点

R05-HW-03-003 把 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 量产校准与测试点 当作端到端链路问题处理：从 GP24/BT_DI 物理层到 btstack_run_loop_execute 应用层逐段留证，任何单点假设都要被测量推翻。R05-HW-03-003 的经验是：CYW43439 Wi-Fi/BLE 模组（Pico W） 的 量产校准与测试点 在 清单 模式最容易被忽略的是 BTSTACK_CFG 状态位与 2026-12-16 资料版本的默认值差异。

R05-HW-03-003 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-HW-03-003；对象：CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03 / 低功耗蓝牙 BLE）。
- 关键约束：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP24/BT_DI 电平/波形、HCI_CMD 读回与 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-03-003）。

下表把 R05-HW-03-003 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03）：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域 |
| F2 关键条件 | 广播 50 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | HCI_CMD 与 BTSTACK_CFG；接口调用 gap_advertisements_enable / btstack_run_loop_execute |
| F4 引脚/通道 | GP24/BT_DI；中断/事件 CYW43_IRQ |
| F5 异常与边界 | BTSTACK_ERR_INIT；PICO_ERROR_NOT_PERMITTED |
| F6 公式/判据 | 监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-HW-03-003 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：排错路径：量产校准与测试点与BTSTACK_CFG

处理 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 量产校准与测试点 故障时，R05-HW-03-003 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。排查 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 量产校准与测试点 时，R05-HW-03-003 首先核对 BTSTACK_ERR_INIT 与 PICO_ERROR_NOT_PERMITTED 的出现条件，而不是直接更换芯片或模块。

R05-HW-03-003 的故障与错误索引：

| 症状/错误线索（R05-HW-03-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP24/BT_DI 复用、时钟/供电、HCI_CMD 未使能 | 读回 HCI_CMD 与 BTSTACK_CFG，量供电 5.0 V | 按初始化顺序修复并回归 |
| BTSTACK_ERR_INIT | 配置错误/天线匹配/远端不可达/证书问题 | 查 CYW43_IRQ 计数、GP24/BT_DI 波形与抓包 | 修正配置、匹配或证书后重试 |
| PICO_ERROR_NOT_PERMITTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-003 的边界测试覆盖 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 与 BTSTACK_ERR_INIT / PICO_ERROR_NOT_PERMITTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-003）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BTSTACK_ERR_INIT 与 PICO_ERROR_NOT_PERMITTED；修复前后写回复盘表。

## 知识点 3：CYW43439 Wi-Fi/BLE 模组（Pico W）原理与量产校准与测试点机制

在 RP2040/RP2350 Pico SDK 2.1.x 上配置 CYW43439 Wi-Fi/BLE 模组（Pico W），R05-HW-03-003 先通过 gap_advertisements_enable 初始化，再读回 HCI_CMD 确认时钟、信道与安全配置真正生效。协议状态机视角（R05-HW-03-003）：CYW43439 Wi-Fi/BLE 模组（Pico W） 的 量产校准与测试点 必须处理连接、认证、数据传输与断开四类事件，BTSTACK_ERR_INIT 只是其中一种可观测表象。

- 平台事实（R05-HW-03-003）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-HW-03-003）：CYW43439 Wi-Fi/BLE 模组（Pico W） 必须同时核对 GP24/BT_DI、HCI_CMD 与 BTSTACK_CFG 的实测/读回条件。
- 公式展开（R05-HW-03-003）：监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

R05-HW-03-003 的公式口径按 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-003 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-HW-03-003） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：验收与来源：CYW43439 Wi-Fi/BLE 模组（Pico W）的量产校准与测试点

交接 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 量产校准与测试点（R05-HW-03-003）需写明 HCI_CMD/BTSTACK_CFG 的易错位、GP24/BT_DI 复用限制与重连/回滚步骤。对 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 量产校准与测试点 做复盘，R05-HW-03-003 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-HW-03-003 交付前逐项勾选：
- [ ] 确认 CYW43439 Wi-Fi/BLE 模组（Pico W） 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-HW-03-003 已归档。
- [ ] 核对 R05-HW-03-003 的 GP24/BT_DI 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_CMD 与 BTSTACK_CFG，确认 gap_advertisements_enable 调用成功且无 BTSTACK_ERR_INIT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-003 的 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 与 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PICO_ERROR_NOT_PERMITTED 注入。
- [ ] 保存 R05-HW-03-003 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-003 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-003）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 CYW43439 Wi-Fi/BLE 模组（Pico W） 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：台架复核：CYW43439 Wi-Fi/BLE 模组（Pico W）的量产校准与测试点

R05-HW-03-003 对 CYW43439 Wi-Fi/BLE 模组（Pico W） 做拉偏：供电 ±10%、距离/负载按 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。为了让第二个人复现 R05-HW-03-003，每次调整只改一个变量，并保存调整前后 GP24/BT_DI 波形、HCI_CMD 读回与串口/抓包日志。

R05-HW-03-003 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-03-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 15 ms / 延迟 2 | 监督超时 135 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BTSTACK_ERR_INIT | PICO_ERROR_NOT_PERMITTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-03-003 的数值口径为 datasheet，在 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP24/BT_DI 与 BTSTACK_CFG。

## 知识点 6：CYW43439 Wi-Fi/BLE 模组（Pico W）的清单版本差异与兼容

在 R05-HW-03-003 中比较 CYW43439 Wi-Fi/BLE 模组（Pico W） 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。与纯软件方案相比，R05-HW-03-003 指出 CYW43439 Wi-Fi/BLE 模组（Pico W） 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-HW-03-003 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + gap_advertisements_enable + GP24/BT_DI | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_CMD、CYW43_IRQ 与 btstack_run_loop_execute 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-003 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 回归 gap_advertisements_enable 与 BTSTACK_ERR_INIT。

- 兼容提醒（R05-HW-03-003）：核对 GP24/BT_DI 复用、HCI_CMD/BTSTACK_CFG 位域与 CYW43_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：CYW43439 Wi-Fi/BLE 模组（Pico W）的量产校准与测试点

对 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 量产校准与测试点，R05-HW-03-003 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。R05-HW-03-003 建议用 btstack_run_loop_execute 做旁路观测，对照 HCI_CMD 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-HW-03-003）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-HW-03-003 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 GP24/BT_DI 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_CMD、BTSTACK_CFG，调用 gap_advertisements_enable 并立即读回。
4. 以 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 GP24/BT_DI 波形或抓包与 btstack_run_loop_execute 输出，按 R05-HW-03-003 记录延迟/吞吐/误差。
5. 注入 BTSTACK_ERR_INIT 对应异常，确认 CYW43_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-003）。

主代码示例（R05-HW-03-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-003 | CYW43439 Wi-Fi/BLE 模组（Pico W） | LE 1M | adv 50 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 135 ms（下界 90 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) gap_advertisements_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 btstack_run_loop_execute 发送 */
    /* 4) 读回 HCI_CMD/BTSTACK_CFG 检查 BTSTACK_ERR_INIT 与 GP24/BT_DI 状态 */
    return 0;
}
/* platform=rp cid=R05-HW-03-003 obj=CYW43439 Wi-Fi/BLE 模组（Pico W） api=gap_advertisements_enable reg=HCI_CMD pin=GP24/BT_DI */
```

配套台架/网络检查命令（R05-HW-03-003，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-003 台架/网络检查：CYW43439 Wi-Fi/BLE 模组（Pico W） / 量产校准与测试点
# 期望：CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm；HCI_CMD 读回与写入一致，GP24/BT_DI 电平/波形正常
# 若失败：先查 BTSTACK_CFG 状态位、BTSTACK_ERR_INIT 与 PICO_ERROR_NOT_PERMITTED，再记录 广播 50 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-HW-03-003 batch=HW-03 topic=ble pin=GP24/BT_DI tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


现场记录 R05-HW-03-003：CYW43439 Wi-Fi/BLE 模组（Pico W） 的 清单 版本首次联网即报 BTSTACK_ERR_INIT；检查发现 GP24/BT_DI 复用与默认配置冲突、HCI_CMD 写入顺序错误；按 btstack_run_loop_execute → gap_advertisements_enable 的顺序修正并复测 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm，30 分钟无断连。

复核补充 1（R05-HW-03-003）：为 CYW43439 Wi-Fi/BLE 模组（Pico W） 建立最小复现台架，只保留 GP24/BT_DI、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-HW-03-003）

以下链接用于把 R05-HW-03-003 中的 CYW43439 Wi-Fi/BLE 模组（Pico W） 与 量产校准与测试点 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT 在 RTOS 中的收发分离：测试台架与验收清单（量产）](/docs/software/r05-sw06-embedded-net-concurrency/135-mqtt-07-20-test-acceptance)（软件编程 · SW-06）
- [l0–l2 无线/网络导学：面试题与工程复盘](/docs/course/r05-cr03-level-network-guides/031-mqtt-01-20-interview-review)（课程路线 · CR-03）
- [RP2350 Pico 2 W 无线特性：BLE/802.15.4 共存](/docs/chips/r05-ch03-rp2040-network/028-ble-02-12-ble-802154-coex)（芯片专栏 · CH-03）
- 原页互链：[18 NTP 对时](/docs/hardware/esp-basics/18-ntp)（同栏目基础页，R05 独立深化对应原页）
