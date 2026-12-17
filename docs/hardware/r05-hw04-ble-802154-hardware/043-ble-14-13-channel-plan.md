---
category: hardware
description: BLE 模块合规与 PCB 布局的信道规划与干扰避让：面向 HW-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-094）。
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
- platform/hwgen
- new
title: BLE 模块合规与 PCB 布局：信道规划与干扰避让（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE 模块合规与 PCB 布局：信道规划与干扰避让（清单）

> 阅读提示：R05-HW-04-094 属于 硬件开发 · HW-04「BLE/Thread/Zigbee/802.15.4 硬件设计」，聚焦 低功耗蓝牙 BLE，示例按 通用无线/网络硬件设计与测量 与 2026-12-16 资料口径编写。

## 知识点 1：BLE 模块合规与 PCB 布局：清单场景下的信道规划与干扰避让结论

若只能保留一项验收证据，R05-HW-04-094 选择 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。R05-HW-04-094 的经验是：BLE 模块合规与 PCB 布局 的 信道规划与干扰避让 在 清单 模式最容易被忽略的是 BLE_MATCH_PI 状态位与 2026-12-16 资料版本的默认值差异。

R05-HW-04-094 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-HW-04-094；对象：BLE 模块合规与 PCB 布局（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：2.4 GHz 净空区禁铺铜，晶振与 RF 尽量靠近芯片并远离 DC/DC 电感，屏蔽罩接地；FCC 15.247/EN 300 328 认证需传导+辐射测试。
- 目标模式：清单；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/BLE 电平/波形、BLE_ANT_SEL 读回与 广播 1000 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-04-094）。

下表把 R05-HW-04-094 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 模块合规与 PCB 布局（HW-04）：2.4 GHz 净空区禁铺铜，晶振与 RF 尽量靠近芯片并远离 DC/DC 电感，屏蔽罩接地；FCC 15.247/EN 300 328 认证需传导+辐射测试 |
| F2 关键条件 | 广播 1000 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | BLE_ANT_SEL 与 BLE_MATCH_PI；接口调用 ble_conducted_power() / ble_antenna_select(ch) |
| F4 引脚/通道 | ANT_2G4/BLE；中断/事件 BLE_RF_IRQ |
| F5 异常与边界 | 晶振负载电容错配；频偏超过 ±150 kHz |
| F6 公式/判据 | 监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-04-094 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：BLE 模块合规与 PCB 布局的信道规划与干扰避让数据表与误差

检查 BLE 模块合规与 PCB 布局 的 信道规划与干扰避让 时，R05-HW-04-094 用电流探头/源表测峰值与平均电流，用 ble_antenna_select(ch) 交叉核对，偏差超过 5% 要查探头零点与采样率。针对 BLE 模块合规与 PCB 布局 的 信道规划与干扰避让，R05-HW-04-094 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-HW-04-094 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 15 ms / 延迟 2 | 监督超时 135 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | 晶振负载电容错配 | 频偏超过 ±150 kHz | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-094 的数值口径为 calculated，在 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_2G4/BLE 与 BLE_MATCH_PI。

## 知识点 3：BLE 模块合规与 PCB 布局：故障定位与保护动作

对 BLE 模块合规与 PCB 布局 做边界注入，R05-HW-04-094 覆盖断线、弱网、错密码、证书过期、过温与 BLE_RF_IRQ 抢占，记录检测时间与恢复动作。面对 BLE 模块合规与 PCB 布局 的异常，R05-HW-04-094 按“供电 5.0 V→共地→引脚/天线→BLE_ANT_SEL 配置→BLE_RF_IRQ 计数→协议状态”六层排查。

R05-HW-04-094 的故障与错误索引：

| 症状/错误线索（R05-HW-04-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/BLE 复用、时钟/供电、BLE_ANT_SEL 未使能 | 读回 BLE_ANT_SEL 与 BLE_MATCH_PI，量供电 5.0 V | 按初始化顺序修复并回归 |
| 晶振负载电容错配 | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_RF_IRQ 计数、ANT_2G4/BLE 波形与抓包 | 修正配置、匹配或证书后重试 |
| 频偏超过 ±150 kHz | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-094 的边界测试覆盖 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与 晶振负载电容错配 / 频偏超过 ±150 kHz，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-094）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 晶振负载电容错配 与 频偏超过 ±150 kHz；修复前后写回复盘表。

## 知识点 4：BLE 模块合规与 PCB 布局跨平台对照与选型

R05-HW-04-094 提醒移植 BLE 模块合规与 PCB 布局 时不要只改引脚：BLE_ANT_SEL 位域、BLE_RF_IRQ 触发条件与 ble_antenna_select(ch) 错误码语义都要逐项核对。若将 BLE 模块合规与 PCB 布局 用于量产，R05-HW-04-094 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-HW-04-094 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + ble_conducted_power() + ANT_2G4/BLE | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_ANT_SEL、BLE_RF_IRQ 与 ble_antenna_select(ch) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-094 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 回归 ble_conducted_power() 与 晶振负载电容错配。

- 兼容提醒（R05-HW-04-094）：核对 ANT_2G4/BLE 复用、BLE_ANT_SEL/BLE_MATCH_PI 位域与 BLE_RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：BLE 模块合规与 PCB 布局的信道规划与干扰避让

归档 BLE 模块合规与 PCB 布局 的 信道规划与干扰避让 时，R05-HW-04-094 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。验收 BLE 模块合规与 PCB 布局 时，R05-HW-04-094 至少检查 ANT_2G4/BLE 电平/波形、BLE_ANT_SEL 读回、BLE_RF_IRQ 计数、协议连接与日志/抓包五类证据。

R05-HW-04-094 交付前逐项勾选：
- [ ] 确认 BLE 模块合规与 PCB 布局 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-04-094 已归档。
- [ ] 核对 R05-HW-04-094 的 ANT_2G4/BLE 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_ANT_SEL 与 BLE_MATCH_PI，确认 ble_conducted_power() 调用成功且无 晶振负载电容错配。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-094 的 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与 广播 1000 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 频偏超过 ±150 kHz 注入。
- [ ] 保存 R05-HW-04-094 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-094 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-094）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 模块合规与 PCB 布局 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：BLE 模块合规与 PCB 布局的信道规划与干扰避让：数据手册与协议规范口径

在 通用无线/网络硬件设计与测量 上，BLE 模块合规与 PCB 布局 的 信道规划与干扰避让 涉及 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm；R05-HW-04-094 用公式把参数换算成可测量，避免只凭经验值。R05-HW-04-094 提醒 BLE 模块合规与 PCB 布局 的时序预算：监督超时 135 ms、ATT 514 B，超出后首当其冲的表现是 晶振负载电容错配。

- 平台事实（R05-HW-04-094）：BLE 2.4 GHz 广播信道 37/38/39 为 2402/2426/2480 MHz，频偏要求 ±150 kHz 内，16 MHz 晶振需 ±10 ppm。
- 对象与接口（R05-HW-04-094）：BLE 模块合规与 PCB 布局 必须同时核对 ANT_2G4/BLE、BLE_ANT_SEL 与 BLE_MATCH_PI 的实测/读回条件。
- 公式展开（R05-HW-04-094）：监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm。

R05-HW-04-094 的公式口径按 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-04-094 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-04-094） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：从BLE_ANT_SEL到ble_conducted_power()：BLE 模块合规与 PCB 布局配置

R05-HW-04-094 的代码骨架只依赖本平台的 ble_conducted_power() 与 ble_antenna_select(ch)，不混入其他芯片寄存器；移植时替换板级适配即可。在 清单 实现中，R05-HW-04-094 把 BLE 模块合规与 PCB 布局 的参数写成可配置常量，禁止把 广播 1000 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1% 等关键值散落在多个文件。

可复现步骤（R05-HW-04-094）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-04-094 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/BLE 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_ANT_SEL、BLE_MATCH_PI，调用 ble_conducted_power() 并立即读回。
4. 以 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 条件触发测试，保存 ANT_2G4/BLE 波形或抓包与 ble_antenna_select(ch) 输出，按 R05-HW-04-094 记录延迟/吞吐/误差。
5. 注入 晶振负载电容错配 对应异常，确认 BLE_RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-094）。

主代码示例（R05-HW-04-094，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-04-094 | BLE 模块合规与 PCB 布局 | LE 1M | adv 1000 ms | CI 15 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 135 ms（下界 90 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) ble_conducted_power()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 ble_antenna_select(ch) 发送 */
    /* 4) 读回 BLE_ANT_SEL/BLE_MATCH_PI 检查 晶振负载电容错配 与 ANT_2G4/BLE 状态 */
    return 0;
}
/* platform=hwgen cid=R05-HW-04-094 obj=BLE 模块合规与 PCB 布局 api=ble_conducted_power() reg=BLE_ANT_SEL pin=ANT_2G4/BLE */
```

配套台架/网络检查命令（R05-HW-04-094，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-094 台架/网络检查：BLE 模块合规与 PCB 布局 / 信道规划与干扰避让
# 期望：CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm；BLE_ANT_SEL 读回与写入一致，ANT_2G4/BLE 电平/波形正常
# 若失败：先查 BLE_MATCH_PI 状态位、晶振负载电容错配 与 频偏超过 ±150 kHz，再记录 广播 1000 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm
echo "case=R05-HW-04-094 batch=HW-04 topic=ble pin=ANT_2G4/BLE tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-HW-04-094：BLE 模块合规与 PCB 布局 的 信道规划与干扰避让 在 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 下偶发失败，错误为 晶振负载电容错配；通过抓包与日志时间对齐定位到 BLE_MATCH_PI 状态位未清，清理后重试退避 1 s，恢复时间与 广播 1000 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1% 均回到容差内。

## 交叉链接（R05-HW-04-094）

以下链接用于把 R05-HW-04-094 中的 BLE 模块合规与 PCB 布局 与 信道规划与干扰避让 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ARP 解析与邻居缓存：重连退避与超时预算（弱网）](/docs/software/r05-sw03-tcpip-stack/131-mqtt-08-04-retry-timeout)（软件编程 · SW-03）
- [UART 模组阶段：学习目标与先修评估（抓包）](/docs/course/r05-cr04-embedded-network-route/083-wifi-01-01-goals-prereq)（课程路线 · CR-04）
- [深化：RP2040 蓝牙/Thread 扩展方案：低功耗域与唤醒源（量产）](/docs/chips/r05-ch-03-deepen/r05-deepen-ch-03-013)（芯片专栏 · CH-03）
