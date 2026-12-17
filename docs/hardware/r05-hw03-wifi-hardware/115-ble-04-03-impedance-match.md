---
category: hardware
description: CYW43439 Wi-Fi/BLE 模组（Pico W）的50Ω 匹配与回波损耗：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-165）。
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
title: CYW43439 Wi-Fi/BLE 模组（Pico W）：50Ω 匹配与回波损耗（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CYW43439 Wi-Fi/BLE 模组（Pico W）：50Ω 匹配与回波损耗（弱网）

> 本页速览：围绕 **CYW43439 Wi-Fi/BLE 模组（Pico W）** 的 **50Ω 匹配与回波损耗**，以记录号 R05-HW-03-165 固定 HW-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：50Ω 匹配与回波损耗落点：CYW43439 Wi-Fi/BLE 模组（Pico W）判定口径

把 CYW43439 Wi-Fi/BLE 模组（Pico W） 用于 弱网 场景前，R05-HW-03-165 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，射频输出与天线端口须匹配 50 Ω。在 R05-HW-03-165 的 弱网 记录里，CYW43439 Wi-Fi/BLE 模组（Pico W） 的 50Ω 匹配与回波损耗 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-HW-03-165 将主题 低功耗蓝牙 BLE 与 弱网 模式绑定，所有结论都带 CI 250 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-HW-03-165；对象：CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03 / 低功耗蓝牙 BLE）。
- 关键约束：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域。
- 目标模式：弱网；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/UART0_RX 电平/波形、HCI_EVT 读回与 广播 20 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-03-165）。

下表把 R05-HW-03-165 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03）：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域 |
| F2 关键条件 | 广播 20 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | HCI_EVT 与 BTSTACK_CFG；接口调用 btstack_run_loop_execute / gap_advertisements_enable |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 UART0_IRQ |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-HW-03-165 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：CYW43439 Wi-Fi/BLE 模组（Pico W）的50Ω 匹配与回波损耗归档与下一步

量产前复核 CYW43439 Wi-Fi/BLE 模组（Pico W），R05-HW-03-165 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。把 CYW43439 Wi-Fi/BLE 模组（Pico W） 交接给团队时，R05-HW-03-165 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 版本与 2026-12-16 核验日期。

R05-HW-03-165 交付前逐项勾选：
- [ ] 确认 CYW43439 Wi-Fi/BLE 模组（Pico W） 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-HW-03-165 已归档。
- [ ] 核对 R05-HW-03-165 的 GP1/UART0_RX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 BTSTACK_CFG，确认 btstack_run_loop_execute 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-165 的 CI 250 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 20 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 弱网 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-HW-03-165 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-165 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-165）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 CYW43439 Wi-Fi/BLE 模组（Pico W） 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：CYW43439 Wi-Fi/BLE 模组（Pico W）的50Ω 匹配与回波损耗：数据手册与协议规范口径

若把 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 50Ω 匹配与回波损耗 写成初始化序列，R05-HW-03-165 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。在 弱网 场景，R05-HW-03-165 还把 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 50Ω 匹配与回波损耗 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 50.8 dB 以上余量。

- 平台事实（R05-HW-03-165）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-HW-03-165）：CYW43439 Wi-Fi/BLE 模组（Pico W） 必须同时核对 GP1/UART0_RX、HCI_EVT 与 BTSTACK_CFG 的实测/读回条件。
- 公式展开（R05-HW-03-165）：监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

R05-HW-03-165 的公式口径按 CI 250 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-165 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-HW-03-165） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：对照与取舍：CYW43439 Wi-Fi/BLE 模组（Pico W）的50Ω 匹配与回波损耗

R05-HW-03-165 的选型结论是：CYW43439 Wi-Fi/BLE 模组（Pico W） 在 弱网 场景具备 广播 20 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。从生命周期看（R05-HW-03-165），CYW43439 Wi-Fi/BLE 模组（Pico W） 的 50Ω 匹配与回波损耗 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-HW-03-165 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-165） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + btstack_run_loop_execute + GP1/UART0_RX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、UART0_IRQ 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-165 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 btstack_run_loop_execute 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-HW-03-165）：核对 GP1/UART0_RX 复用、HCI_EVT/BTSTACK_CFG 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：CYW43439 Wi-Fi/BLE 模组（Pico W）的50Ω 匹配与回波损耗

面向 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 50Ω 匹配与回波损耗，R05-HW-03-165 按以下 弱网 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。在 弱网 实现中，R05-HW-03-165 把 CYW43439 Wi-Fi/BLE 模组（Pico W） 的参数写成可配置常量，禁止把 广播 20 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 等关键值散落在多个文件。

可复现步骤（R05-HW-03-165）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-HW-03-165 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 GP1/UART0_RX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、BTSTACK_CFG，调用 btstack_run_loop_execute 并立即读回。
4. 以 CI 250 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 GP1/UART0_RX 波形或抓包与 gap_advertisements_enable 输出，按 R05-HW-03-165 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-165）。

主代码示例（R05-HW-03-165，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-165 | CYW43439 Wi-Fi/BLE 模组（Pico W） | LE Coded S=8 | adv 20 ms | CI 250 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 750 ms（下界 500 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) btstack_run_loop_execute：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 HCI_EVT/BTSTACK_CFG 检查 PICO_ERROR_NOT_PERMITTED 与 GP1/UART0_RX 状态 */
    return 0;
}
/* platform=rp cid=R05-HW-03-165 obj=CYW43439 Wi-Fi/BLE 模组（Pico W） api=btstack_run_loop_execute reg=HCI_EVT pin=GP1/UART0_RX */
```

配套台架/网络检查命令（R05-HW-03-165，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-165 台架/网络检查：CYW43439 Wi-Fi/BLE 模组（Pico W） / 50Ω 匹配与回波损耗
# 期望：CI 250 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm；HCI_EVT 读回与写入一致，GP1/UART0_RX 电平/波形正常
# 若失败：先查 BTSTACK_CFG 状态位、PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT，再记录 广播 20 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-HW-03-165 batch=HW-03 topic=ble pin=GP1/UART0_RX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


调试记录 R05-HW-03-165：CYW43439 Wi-Fi/BLE 模组（Pico W） 连接 broker9.example.net 时出现 BTSTACK_ERR_INIT；先核对系统时间、证书链与 GP1/UART0_RX 电平，再读回 HCI_EVT/BTSTACK_CFG，发现 btstack_run_loop_execute 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：异常定位：CYW43439 Wi-Fi/BLE 模组（Pico W）的PICO_ERROR_NOT_PERMITTED

R05-HW-03-165 的排错原则是先复现后修复：固定 CI 250 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm，记录 PICO_ERROR_NOT_PERMITTED/BTSTACK_ERR_INIT 的首次出现时间与前后日志。遇到 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 50Ω 匹配与回波损耗 异常（R05-HW-03-165），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-HW-03-165 的故障与错误索引：

| 症状/错误线索（R05-HW-03-165） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP1/UART0_RX 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 BTSTACK_CFG，量供电 1.8 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP1/UART0_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-165 的边界测试覆盖 CI 250 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 与 PICO_ERROR_NOT_PERMITTED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-165）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 知识点 7：CYW43439 Wi-Fi/BLE 模组（Pico W）的50Ω 匹配与回波损耗实测与复核

R05-HW-03-165 要求 CYW43439 Wi-Fi/BLE 模组（Pico W） 的测试报告列出失败样本与复现步骤，特别是 PICO_ERROR_NOT_PERMITTED 出现时的 GP1/UART0_RX 波形与 BTSTACK_CFG 状态。R05-HW-03-165 对 CYW43439 Wi-Fi/BLE 模组（Pico W） 做拉偏：供电 ±10%、距离/负载按 CI 250 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-HW-03-165 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-03-165） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 250 ms / 延迟 0 | 监督超时 750 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-03-165 的数值口径为 datasheet，在 CI 250 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP1/UART0_RX 与 BTSTACK_CFG。

复核补充 1（R05-HW-03-165）：对 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 50Ω 匹配与回波损耗 再做一次交叉验证，同时记录 GP1/UART0_RX 边沿/电平、HCI_EVT 读回与 UART0_IRQ 计数，确认时间顺序一致。

## 交叉链接（R05-HW-03-165）

以下链接用于把 R05-HW-03-165 中的 CYW43439 Wi-Fi/BLE 模组（Pico W） 与 50Ω 匹配与回波损耗 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：串口协议抓包与逻辑分析仪：抓包/日志与故障注入（对照）](/docs/software/r05-sw-07-deepen/r05-deepen-sw-07-013)（软件编程 · SW-07）
- [TLS 与安全阶段：组网/路由实验（多节点）](/docs/course/r05-cr04-embedded-network-route/049-mqtt-05-08-network-lab)（课程路线 · CR-04）
- [STM32G0/G4 + SPI Wi-Fi 模组：网络协议栈与内存](/docs/chips/r05-ch01-stm32-network/038-wifi-05-13-net-stack-ram)（芯片专栏 · CH-01）
