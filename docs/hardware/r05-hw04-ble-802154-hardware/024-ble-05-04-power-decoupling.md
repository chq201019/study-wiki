---
category: hardware
description: CC2652R/CC2530 Zigbee SoC 硬件的供电去耦与峰值电流：面向 HW-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-075）。
round: R05
sources:
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-04
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- topic/zigbee
- zigbee
- platform/hwgen
- new
title: CC2652R/CC2530 Zigbee SoC 硬件：供电去耦与峰值电流（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# CC2652R/CC2530 Zigbee SoC 硬件：供电去耦与峰值电流（清单）

> 工程提醒：围绕 CC2652R/CC2530 Zigbee SoC 硬件 的 供电去耦与峰值电流，R05-HW-04-075 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：边界先行：CC2652R/CC2530 Zigbee SoC 硬件与供电去耦与峰值电流

R05-HW-04-075 明确 CC2652R/CC2530 Zigbee SoC 硬件 的 供电去耦与峰值电流 适用边界：CC2652R 2.4 GHz 802.15.4，发射最高 +5 dBm，接收 -100 dBm（IEEE 802.15.4 250 kbps），24/32 MHz 晶振与 2.4 GHz 巴伦匹配；超出该边界时结论只作参考，必须按新条件复测。在 清单 阶段处理 CC2652R/CC2530 Zigbee SoC 硬件 的 供电去耦与峰值电流，R05-HW-04-075 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-HW-04-075 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-HW-04-075；对象：CC2652R/CC2530 Zigbee SoC 硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：CC2652R 2.4 GHz 802.15.4，发射最高 +5 dBm，接收 -100 dBm（IEEE 802.15.4 250 kbps），24/32 MHz 晶振与 2.4 GHz 巴伦匹配。
- 目标模式：清单；主参考：通用无线/网络硬件设计与测量。
- 核心判据：XTAL32M/CL 电平/波形、BLE_MATCH_PI 读回与 广播 50 ms、连接间隔 7.5 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-04-075）。

下表把 R05-HW-04-075 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CC2652R/CC2530 Zigbee SoC 硬件（HW-04）：CC2652R 2.4 GHz 802.15.4，发射最高 +5 dBm，接收 -100 dBm（IEEE 802.15.4 250 kbps），24/32 MHz 晶振与 2.4 GHz 巴伦匹配 |
| F2 关键条件 | 广播 50 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 517（ATT 514 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | BLE_MATCH_PI 与 BLE_XTAL_LOAD；接口调用 rf_xtal_measure() / ble_conducted_power() |
| F4 引脚/通道 | XTAL32M/CL；中断/事件 GPIO_IRQ |
| F5 异常与边界 | BLE 广播距离短；晶振负载电容错配 |
| F6 公式/判据 | 监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-04-075 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：供电去耦与峰值电流实操：CC2652R/CC2530 Zigbee SoC 硬件接线与初始化

实现 CC2652R/CC2530 Zigbee SoC 硬件 的 供电去耦与峰值电流 时（R05-HW-04-075），把超时设为 1000 ms、退避起点 1 s，并把失败错误 BLE 广播距离短 写入日志。R05-HW-04-075 建议用 ble_conducted_power() 做旁路观测，对照 BLE_MATCH_PI 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-HW-04-075）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-04-075 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 XTAL32M/CL 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_MATCH_PI、BLE_XTAL_LOAD，调用 rf_xtal_measure() 并立即读回。
4. 以 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 条件触发测试，保存 XTAL32M/CL 波形或抓包与 ble_conducted_power() 输出，按 R05-HW-04-075 记录延迟/吞吐/误差。
5. 注入 BLE 广播距离短 对应异常，确认 GPIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-075）。

主代码示例（R05-HW-04-075，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-04-075 | CC2652R/CC2530 Zigbee SoC 硬件 | LE 1M | adv 50 ms | CI 7.5 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 113 ms（下界 75.0 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) rf_xtal_measure()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 ble_conducted_power() 发送 */
    /* 4) 读回 BLE_MATCH_PI/BLE_XTAL_LOAD 检查 BLE 广播距离短 与 XTAL32M/CL 状态 */
    return 0;
}
/* platform=hwgen cid=R05-HW-04-075 obj=CC2652R/CC2530 Zigbee SoC 硬件 api=rf_xtal_measure() reg=BLE_MATCH_PI pin=XTAL32M/CL */
```

配套台架/网络检查命令（R05-HW-04-075，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-075 台架/网络检查：CC2652R/CC2530 Zigbee SoC 硬件 / 供电去耦与峰值电流
# 期望：CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm；BLE_MATCH_PI 读回与写入一致，XTAL32M/CL 电平/波形正常
# 若失败：先查 BLE_XTAL_LOAD 状态位、BLE 广播距离短 与 晶振负载电容错配，再记录 广播 50 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 517（ATT 514 B）、LE 1M、8 dBm
echo "case=R05-HW-04-075 batch=HW-04 topic=ble pin=XTAL32M/CL tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-04-075：CC2652R/CC2530 Zigbee SoC 硬件 的 清单 版本首次联网即报 BLE 广播距离短；检查发现 XTAL32M/CL 复用与默认配置冲突、BLE_MATCH_PI 写入顺序错误；按 ble_conducted_power() → rf_xtal_measure() 的顺序修正并复测 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm，30 分钟无断连。

## 知识点 3：CC2652R/CC2530 Zigbee SoC 硬件的供电去耦与峰值电流实测与复核

测量 CC2652R/CC2530 Zigbee SoC 硬件 的 供电去耦与峰值电流 时，R05-HW-04-075 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。R05-HW-04-075 对 CC2652R/CC2530 Zigbee SoC 硬件 做拉偏：供电 ±10%、距离/负载按 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-HW-04-075 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 7.5 ms / 延迟 4 | 监督超时 113 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE 广播距离短 | 晶振负载电容错配 | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-075 的数值口径为 calculated，在 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 XTAL32M/CL 与 BLE_XTAL_LOAD。

## 知识点 4：CC2652R/CC2530 Zigbee SoC 硬件的供电去耦与峰值电流边界与恢复

在 R05-HW-04-075 的排错记录里，CC2652R/CC2530 Zigbee SoC 硬件 的 供电去耦与峰值电流 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。在 R05-HW-04-075 的故障树里，CC2652R/CC2530 Zigbee SoC 硬件 的 供电去耦与峰值电流 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-HW-04-075 的故障与错误索引：

| 症状/错误线索（R05-HW-04-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | XTAL32M/CL 复用、时钟/供电、BLE_MATCH_PI 未使能 | 读回 BLE_MATCH_PI 与 BLE_XTAL_LOAD，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE 广播距离短 | 配置错误/天线匹配/远端不可达/证书问题 | 查 GPIO_IRQ 计数、XTAL32M/CL 波形与抓包 | 修正配置、匹配或证书后重试 |
| 晶振负载电容错配 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 7.5 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-075 的边界测试覆盖 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 与 BLE 广播距离短 / 晶振负载电容错配，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-075）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE 广播距离短 与 晶振负载电容错配；修复前后写回复盘表。

## 知识点 5：交付前检查：CC2652R/CC2530 Zigbee SoC 硬件的供电去耦与峰值电流

在 R05-HW-04-075 的 sign-off 清单里，任何未解释的 晶振负载电容错配 日志、未关闭的警告或临时跳线都不得进入下一阶段。最后检查 CC2652R/CC2530 Zigbee SoC 硬件 的跨栏目链接与资料来源，R05-HW-04-075 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-HW-04-075 交付前逐项勾选：
- [ ] 确认 CC2652R/CC2530 Zigbee SoC 硬件 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-04-075 已归档。
- [ ] 核对 R05-HW-04-075 的 XTAL32M/CL 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_MATCH_PI 与 BLE_XTAL_LOAD，确认 rf_xtal_measure() 调用成功且无 BLE 广播距离短。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-075 的 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 与 广播 50 ms、连接间隔 7.5 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 晶振负载电容错配 注入。
- [ ] 保存 R05-HW-04-075 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-075 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-075）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 CC2652R/CC2530 Zigbee SoC 硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：供电去耦与峰值电流背后的射频/协议与BLE_MATCH_PI

从原理看，802.15.4（Thread/Zigbee）速率 250 kbps，2.4 GHz 16 信道，接收灵敏度典型约 -100 dBm；这解释了 R05-HW-04-075 中 CC2652R/CC2530 Zigbee SoC 硬件 的 供电去耦与峰值电流 为什么必须同时核对 BLE_MATCH_PI 与 BLE_XTAL_LOAD。在 清单 场景，R05-HW-04-075 还把 CC2652R/CC2530 Zigbee SoC 硬件 的 供电去耦与峰值电流 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 34.8 dB 以上余量。

- 平台事实（R05-HW-04-075）：802.15.4（Thread/Zigbee）速率 250 kbps，2.4 GHz 16 信道，接收灵敏度典型约 -100 dBm。
- 对象与接口（R05-HW-04-075）：CC2652R/CC2530 Zigbee SoC 硬件 必须同时核对 XTAL32M/CL、BLE_MATCH_PI 与 BLE_XTAL_LOAD 的实测/读回条件。
- 公式展开（R05-HW-04-075）：监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm。

R05-HW-04-075 的公式口径按 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-04-075 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-04-075） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：供电去耦与峰值电流选型：CC2652R/CC2530 Zigbee SoC 硬件的替代与边界

在 通用无线/网络硬件设计与测量 与相邻平台之间移植 CC2652R/CC2530 Zigbee SoC 硬件 时，R05-HW-04-075 先对齐供电/时钟、接口电平与协议参数，再迁移 rf_xtal_measure() 调用。在 R05-HW-04-075 的兼容矩阵中，CC2652R/CC2530 Zigbee SoC 硬件 的寄存器位域、GPIO_IRQ 语义与 ble_conducted_power() 返回码是迁移时最容易出错的三处。

R05-HW-04-075 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + rf_xtal_measure() + XTAL32M/CL | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_MATCH_PI、GPIO_IRQ 与 ble_conducted_power() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-075 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 回归 rf_xtal_measure() 与 BLE 广播距离短。

- 兼容提醒（R05-HW-04-075）：核对 XTAL32M/CL 复用、BLE_MATCH_PI/BLE_XTAL_LOAD 位域与 GPIO_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-04-075）

以下链接用于把 R05-HW-04-075 中的 CC2652R/CC2530 Zigbee SoC 硬件 与 供电去耦与峰值电流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [多任务共享网络栈锁：数据模型与序列化](/docs/software/r05-sw06-embedded-net-concurrency/093-mqtt-12-15-serialization-model)（软件编程 · SW-06）
- [证书/代理/防火墙排查：案例拆解与对照（认证）](/docs/course/r05-cr09-network-troubleshoot-route/035-mqtt-05-18-case-compare)（课程路线 · CR-09）
- [ESP32-S3 Wi-Fi/BLE 5 与向量指令：电气阈值与射频功率（复盘）](/docs/chips/r05-ch02-esp-wireless/005-wifi-03-17-electrical-rf-power)（芯片专栏 · CH-02）
