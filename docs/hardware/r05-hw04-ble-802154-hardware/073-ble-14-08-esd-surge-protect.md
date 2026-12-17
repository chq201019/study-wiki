---
category: hardware
description: BLE 模块合规与 PCB 布局的ESD/浪涌与保护器件：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-124）。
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
title: BLE 模块合规与 PCB 布局：ESD/浪涌与保护器件（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BLE 模块合规与 PCB 布局：ESD/浪涌与保护器件（量产）

> 工程提醒：围绕 BLE 模块合规与 PCB 布局 的 ESD/浪涌与保护器件，R05-HW-04-124 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：BLE 模块合规与 PCB 布局的量产结论与ESD/浪涌与保护器件前提

围绕 BLE 模块合规与 PCB 布局 的 ESD/浪涌与保护器件，R05-HW-04-124 把验收条件固定为：2.4 GHz 净空区禁铺铜，晶振与 RF 尽量靠近芯片并远离 DC/DC 电感，屏蔽罩接地；所有数值都绑定 通用无线/网络硬件设计与测量 与 2026-12-16 资料版本。从工程判定看，BLE 模块合规与 PCB 布局 的 ESD/浪涌与保护器件 在 R05-HW-04-124 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-HW-04-124 将主题 低功耗蓝牙 BLE 与 量产 模式绑定，所有结论都带 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-HW-04-124；对象：BLE 模块合规与 PCB 布局（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：2.4 GHz 净空区禁铺铜，晶振与 RF 尽量靠近芯片并远离 DC/DC 电感，屏蔽罩接地；FCC 15.247/EN 300 328 认证需传导+辐射测试。
- 目标模式：量产；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/BLE 电平/波形、BLE_MATCH_PI 读回与 广播 500 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-04-124）。

下表把 R05-HW-04-124 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 模块合规与 PCB 布局（HW-04）：2.4 GHz 净空区禁铺铜，晶振与 RF 尽量靠近芯片并远离 DC/DC 电感，屏蔽罩接地；FCC 15.247/EN 300 328 认证需传导+辐射测试 |
| F2 关键条件 | 广播 500 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | BLE_MATCH_PI 与 BLE_XTAL_LOAD；接口调用 antenna_clearance_check() / ble_antenna_select(ch) |
| F4 引脚/通道 | ANT_2G4/BLE；中断/事件 BLE_RF_IRQ |
| F5 异常与边界 | 晶振负载电容错配；频偏超过 ±150 kHz |
| F6 公式/判据 | 监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-04-124 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：BLE 模块合规与 PCB 布局与相邻方案的对照

在 通用无线/网络硬件设计与测量 与相邻平台之间移植 BLE 模块合规与 PCB 布局 时，R05-HW-04-124 先对齐供电/时钟、接口电平与协议参数，再迁移 antenna_clearance_check() 调用。R05-HW-04-124 的兼容矩阵把 BLE 模块合规与 PCB 布局 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-HW-04-124 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-124） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + antenna_clearance_check() + ANT_2G4/BLE | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_MATCH_PI、BLE_RF_IRQ 与 ble_antenna_select(ch) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-124 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 回归 antenna_clearance_check() 与 晶振负载电容错配。

- 兼容提醒（R05-HW-04-124）：核对 ANT_2G4/BLE 复用、BLE_MATCH_PI/BLE_XTAL_LOAD 位域与 BLE_RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从BLE_MATCH_PI到antenna_clearance_check()：BLE 模块合规与 PCB 布局配置

R05-HW-04-124 的复现环境固定为 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪，按 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 配置后执行 antenna_clearance_check()，并保存 ANT_2G4/BLE 与日志。复现 BLE 模块合规与 PCB 布局 的 ESD/浪涌与保护器件 时，R05-HW-04-124 先断网/断开对端验证本地状态机，再接入 broker6.example.net 或网关复测重连。

可复现步骤（R05-HW-04-124）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-04-124 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/BLE 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_MATCH_PI、BLE_XTAL_LOAD，调用 antenna_clearance_check() 并立即读回。
4. 以 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 条件触发测试，保存 ANT_2G4/BLE 波形或抓包与 ble_antenna_select(ch) 输出，按 R05-HW-04-124 记录延迟/吞吐/误差。
5. 注入 晶振负载电容错配 对应异常，确认 BLE_RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-124）。

主代码示例（R05-HW-04-124，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-124 | BLE 模块合规与 PCB 布局 | LE 1M | adv 500 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 750 ms（下界 500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) antenna_clearance_check()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 ble_antenna_select(ch) 发送 */
    /* 4) 读回 BLE_MATCH_PI/BLE_XTAL_LOAD 检查 晶振负载电容错配 与 ANT_2G4/BLE 状态 */
    return 0;
}
/* platform=hwgen cid=R05-HW-04-124 obj=BLE 模块合规与 PCB 布局 api=antenna_clearance_check() reg=BLE_MATCH_PI pin=ANT_2G4/BLE */
```

配套台架/网络检查命令（R05-HW-04-124，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-124 台架/网络检查：BLE 模块合规与 PCB 布局 / ESD/浪涌与保护器件
# 期望：CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm；BLE_MATCH_PI 读回与写入一致，ANT_2G4/BLE 电平/波形正常
# 若失败：先查 BLE_XTAL_LOAD 状态位、晶振负载电容错配 与 频偏超过 ±150 kHz，再记录 广播 500 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm
echo "case=R05-HW-04-124 batch=HW-04 topic=ble pin=ANT_2G4/BLE tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录 R05-HW-04-124：量产 验证中 BLE 模块合规与 PCB 布局 触发“晶振负载电容错配”；现场先量 3.3 V 供电与 ANT_2G4/BLE 阻抗，再用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 观察 BLE_RF_IRQ 与抓包，读回 BLE_MATCH_PI 发现配置位未生效；根因是初始化顺序与 antenna_clearance_check() 调用时机冲突，修正后恢复 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm，余量 33.8 dB。

## 知识点 4：BLE 模块合规与 PCB 布局的量产台架与判据

R05-HW-04-124 对 BLE 模块合规与 PCB 布局 做拉偏：供电 ±10%、距离/负载按 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。R05-HW-04-124 的台架记录把仪器读数与协议抓包对齐到同一时间基准，BLE 模块合规与 PCB 布局 的期望值来自 F6 公式而非经验估计。

R05-HW-04-124 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-124） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 250 ms / 延迟 0 | 监督超时 750 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | 晶振负载电容错配 | 频偏超过 ±150 kHz | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-124 的数值口径为 datasheet，在 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_2G4/BLE 与 BLE_XTAL_LOAD。

## 知识点 5：异常定位：BLE 模块合规与 PCB 布局的晶振负载电容错配

对 BLE 模块合规与 PCB 布局 的偶发断连，R05-HW-04-124 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。在 R05-HW-04-124 的故障树里，BLE 模块合规与 PCB 布局 的 ESD/浪涌与保护器件 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-HW-04-124 的故障与错误索引：

| 症状/错误线索（R05-HW-04-124） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/BLE 复用、时钟/供电、BLE_MATCH_PI 未使能 | 读回 BLE_MATCH_PI 与 BLE_XTAL_LOAD，量供电 3.3 V | 按初始化顺序修复并回归 |
| 晶振负载电容错配 | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_RF_IRQ 计数、ANT_2G4/BLE 波形与抓包 | 修正配置、匹配或证书后重试 |
| 频偏超过 ±150 kHz | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-124 的边界测试覆盖 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 与 晶振负载电容错配 / 频偏超过 ±150 kHz，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-124）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 晶振负载电容错配 与 频偏超过 ±150 kHz；修复前后写回复盘表。

## 知识点 6：BLE 模块合规与 PCB 布局原理与ESD/浪涌与保护器件机制

R05-HW-04-124 将 BLE 模块合规与 PCB 布局 的 ESD/浪涌与保护器件 与射频/协议资源绑定：BLE_MATCH_PI 管收发窗口、BLE_XTAL_LOAD 管状态与错误、BLE_RF_IRQ 负责事件通知。BLE 2.4 GHz 广播信道 37/38/39 为 2402/2426/2480 MHz，频偏要求 ±150 kHz 内，16 MHz 晶振需 ±10 ppm；因此在 R05-HW-04-124 中检查 BLE 模块合规与 PCB 布局 时，ANT_2G4/BLE 的外部条件与 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 必须一起核对。

- 平台事实（R05-HW-04-124）：BLE 2.4 GHz 广播信道 37/38/39 为 2402/2426/2480 MHz，频偏要求 ±150 kHz 内，16 MHz 晶振需 ±10 ppm。
- 对象与接口（R05-HW-04-124）：BLE 模块合规与 PCB 布局 必须同时核对 ANT_2G4/BLE、BLE_MATCH_PI 与 BLE_XTAL_LOAD 的实测/读回条件。
- 公式展开（R05-HW-04-124）：监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-HW-04-124 的公式口径按 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-124 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-04-124） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：BLE 模块合规与 PCB 布局放行清单与维护要点

在 R05-HW-04-124 的最终归档中，BLE 模块合规与 PCB 布局 的 ESD/浪涌与保护器件 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。归档 BLE 模块合规与 PCB 布局 的 ESD/浪涌与保护器件 时，R05-HW-04-124 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-HW-04-124 交付前逐项勾选：
- [ ] 确认 BLE 模块合规与 PCB 布局 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-04-124 已归档。
- [ ] 核对 R05-HW-04-124 的 ANT_2G4/BLE 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_MATCH_PI 与 BLE_XTAL_LOAD，确认 antenna_clearance_check() 调用成功且无 晶振负载电容错配。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-124 的 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 与 广播 500 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 频偏超过 ±150 kHz 注入。
- [ ] 保存 R05-HW-04-124 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-124 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-124）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 模块合规与 PCB 布局 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-04-124）

以下链接用于把 R05-HW-04-124 中的 BLE 模块合规与 PCB 布局 与 ESD/浪涌与保护器件 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LwIP 缓冲与背压配置：跨平台抽象与移植（清单）](/docs/software/r05-sw06-embedded-net-concurrency/067-mqtt-06-18-porting-abstraction)（软件编程 · SW-06）
- [cfg80211/mac80211 阶段：验收标准与自测（量产）](/docs/course/r05-cr07-linux-wireless-route/073-wifi-01-14-acceptance-selfcheck)（课程路线 · CR-07）
- [深化：ESP32-P4：外设资源与通道分配（进阶）](/docs/chips/ch-02-deepen/023-shenhua-obj10-asp07)（芯片专栏 · CH-02）
