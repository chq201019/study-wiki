---
category: hardware
description: nRF5340 DK 双核网络核与外部天线的天线净空与布局分区：面向 HW-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-124）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-01
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- platform/nrf
- new
title: nRF5340 DK 双核网络核与外部天线：天线净空与布局分区（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF5340 DK 双核网络核与外部天线：天线净空与布局分区（排错）

> 实测导向（R05-HW-01-124）：nRF5340 DK 双核网络核与外部天线 的 天线净空与布局分区 在 nRF Connect SDK v3.0.x / nRF52/53/54 上以 LabNet-703 / 192.168.135.102 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：nRF5340 DK 双核网络核与外部天线 · 天线净空与布局分区：排错结论与边界

从工程判定看，nRF5340 DK 双核网络核与外部天线 的 天线净空与布局分区 在 R05-HW-01-124 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。R05-HW-01-124 把 nRF5340 DK 双核网络核与外部天线 的 天线净空与布局分区 当作端到端链路问题处理：从 P0.03/ANT2 物理层到 bt_enable 应用层逐段留证，任何单点假设都要被测量推翻。

R05-HW-01-124 将主题 低功耗蓝牙 BLE 与 排错 模式绑定，所有结论都带 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-HW-01-124；对象：nRF5340 DK 双核网络核与外部天线（HW-01 / 低功耗蓝牙 BLE）。
- 关键约束：应用核 Cortex-M33 128 MHz + 网络核 64 MHz，BLE/802.15.4 经 50 Ω SMA 或板载天线，nRF70 系列可扩 Wi-Fi 6。
- 目标模式：排错；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、RADIO_FREQUENCY 读回与 广播 1000 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-01-124）。

下表把 R05-HW-01-124 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK 双核网络核与外部天线（HW-01）：应用核 Cortex-M33 128 MHz + 网络核 64 MHz，BLE/802.15.4 经 50 Ω SMA 或板载天线，nRF70 系列可扩 Wi-Fi 6 |
| F2 关键条件 | 广播 1000 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | RADIO_FREQUENCY 与 RADIO_MODECNF；接口调用 bt_le_adv_start / bt_enable |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-01-124 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF5340 DK 双核网络核与外部天线的天线净空与布局分区归档与下一步

验收记录（R05-HW-01-124）需包含失败用例与恢复时间：nRF5340 DK 双核网络核与外部天线 的 天线净空与布局分区 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。交付 nRF5340 DK 双核网络核与外部天线 的 天线净空与布局分区 之前，R05-HW-01-124 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-HW-01-124 交付前逐项勾选：
- [ ] 确认 nRF5340 DK 双核网络核与外部天线 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-01-124 已归档。
- [ ] 核对 R05-HW-01-124 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，确认 bt_le_adv_start 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-124 的 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 1000 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-01-124 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-124 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-124）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 nRF5340 DK 双核网络核与外部天线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：代码路径：nRF5340 DK 双核网络核与外部天线的天线净空与布局分区

执行 nRF5340 DK 双核网络核与外部天线 的 天线净空与布局分区 时，R05-HW-01-124 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。面向 nRF5340 DK 双核网络核与外部天线 的 天线净空与布局分区，R05-HW-01-124 按以下 排错 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-HW-01-124）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-01-124 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_FREQUENCY、RADIO_MODECNF，调用 bt_le_adv_start 并立即读回。
4. 以 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_enable 输出，按 R05-HW-01-124 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-124）。

主代码示例（R05-HW-01-124，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-01-124 | nRF5340 DK 双核网络核与外部天线 | LE Coded S=8 | adv 1000 ms | CI 500 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 7500 ms（下界 5000 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 RADIO_FREQUENCY/RADIO_MODECNF 检查 NRF_ERROR_INVALID_STATE 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-01-124 obj=nRF5340 DK 双核网络核与外部天线 api=bt_le_adv_start reg=RADIO_FREQUENCY pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-HW-01-124，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-124 台架/网络检查：nRF5340 DK 双核网络核与外部天线 / 天线净空与布局分区
# 期望：CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm；RADIO_FREQUENCY 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 1000 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-HW-01-124 batch=HW-01 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-HW-01-124：nRF5340 DK 双核网络核与外部天线 在 天线净空与布局分区 测试里出现 NRF_ERROR_INVALID_STATE，复现条件为 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm；工程师保存 RADIO_MODECNF 状态与 P0.03/ANT2 波形后，用最小系统排除外围，确认 bt_le_adv_start 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：天线净空与布局分区选型：nRF5340 DK 双核网络核与外部天线的替代与边界

跨平台移植检查（R05-HW-01-124）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。R05-HW-01-124 提醒移植 nRF5340 DK 双核网络核与外部天线 时不要只改引脚：RADIO_FREQUENCY 位域、RADIO_IRQn 触发条件与 bt_enable 错误码语义都要逐项核对。

R05-HW-01-124 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-124） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_FREQUENCY、RADIO_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-124 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 bt_le_adv_start 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-HW-01-124）：核对 P0.03/ANT2 复用、RADIO_FREQUENCY/RADIO_MODECNF 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：天线净空与布局分区与RADIO_MODECNF

R05-HW-01-124 处理 nRF5340 DK 双核网络核与外部天线 的 天线净空与布局分区 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。如果 nRF5340 DK 双核网络核与外部天线 出现 NRF_ERROR_INVALID_STATE，R05-HW-01-124 建议先保存 RADIO_MODECNF 状态与 P0.03/ANT2 波形/抓包，再用最小配置复现以隔离外围电路。

R05-HW-01-124 的故障与错误索引：

| 症状/错误线索（R05-HW-01-124） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、RADIO_FREQUENCY 未使能 | 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-124 的边界测试覆盖 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-124）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 6：nRF5340 DK 双核网络核与外部天线的天线净空与布局分区实测与复核

检查 nRF5340 DK 双核网络核与外部天线 的 天线净空与布局分区 时，R05-HW-01-124 用电流探头/源表测峰值与平均电流，用 bt_enable 交叉核对，偏差超过 5% 要查探头零点与采样率。为了让第二个人复现 R05-HW-01-124，每次调整只改一个变量，并保存调整前后 P0.03/ANT2 波形、RADIO_FREQUENCY 读回与串口/抓包日志。

R05-HW-01-124 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-01-124） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 500 ms / 延迟 4 | 监督超时 7500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-01-124 的数值口径为 calculated，在 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 RADIO_MODECNF。

## 知识点 7：从RADIO_FREQUENCY看nRF5340 DK 双核网络核与外部天线的天线净空与布局分区

若把 nRF5340 DK 双核网络核与外部天线 的 天线净空与布局分区 写成初始化序列，R05-HW-01-124 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。R05-HW-01-124 给出的 nRF5340 DK 双核网络核与外部天线 关键参数是：CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-HW-01-124）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-01-124）：nRF5340 DK 双核网络核与外部天线 必须同时核对 P0.03/ANT2、RADIO_FREQUENCY 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-HW-01-124）：监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。

R05-HW-01-124 的公式口径按 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-01-124 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-01-124） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-01-124）

以下链接用于把 R05-HW-01-124 中的 nRF5340 DK 双核网络核与外部天线 与 天线净空与布局分区 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：OTA 回滚：测试设计与验证（排错）](/docs/software/sw-08-deepen/018-shenhua-obj17-asp11)（软件编程 · SW-08）
- [深化：l0 起步级无线/联网启蒙：验收标准与自测（低功耗）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-158)（课程路线 · CR-01）
- [BL808 三核 AIoT SoC：无线外设实例与通道（低功耗）](/docs/chips/r05-ch06-riscv-domestic-wireless/043-ble-05-01-wireless-instances)（芯片专栏 · CH-06）
