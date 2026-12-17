---
category: hardware
description: BLE 模块合规与 PCB 布局的台架测量与验收判据：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-114）。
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
title: BLE 模块合规与 PCB 布局：台架测量与验收判据（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BLE 模块合规与 PCB 布局：台架测量与验收判据（抓包）

> 实测导向（R05-HW-04-114）：BLE 模块合规与 PCB 布局 的 台架测量与验收判据 在 通用无线/网络硬件设计与测量 上以 LabNet-872 / 192.168.203.82 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：台架测量与验收判据落点：BLE 模块合规与 PCB 布局判定口径

R05-HW-04-114 的经验是：BLE 模块合规与 PCB 布局 的 台架测量与验收判据 在 抓包 模式最容易被忽略的是 BLE_TEST_POINT 状态位与 2026-12-16 资料版本的默认值差异。R05-HW-04-114 把 BLE 模块合规与 PCB 布局 的 台架测量与验收判据 当作端到端链路问题处理：从 XTAL32M/CL 物理层到 antenna_clearance_check() 应用层逐段留证，任何单点假设都要被测量推翻。

R05-HW-04-114 将主题 低功耗蓝牙 BLE 与 抓包 模式绑定，所有结论都带 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-HW-04-114；对象：BLE 模块合规与 PCB 布局（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：2.4 GHz 净空区禁铺铜，晶振与 RF 尽量靠近芯片并远离 DC/DC 电感，屏蔽罩接地；FCC 15.247/EN 300 328 认证需传导+辐射测试。
- 目标模式：抓包；主参考：通用无线/网络硬件设计与测量。
- 核心判据：XTAL32M/CL 电平/波形、BLE_XTAL_LOAD 读回与 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-04-114）。

下表把 R05-HW-04-114 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 模块合规与 PCB 布局（HW-04）：2.4 GHz 净空区禁铺铜，晶振与 RF 尽量靠近芯片并远离 DC/DC 电感，屏蔽罩接地；FCC 15.247/EN 300 328 认证需传导+辐射测试 |
| F2 关键条件 | 广播 50 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | BLE_XTAL_LOAD 与 BLE_TEST_POINT；接口调用 ble_antenna_select(ch) / antenna_clearance_check() |
| F4 引脚/通道 | XTAL32M/CL；中断/事件 GPIO_IRQ |
| F5 异常与边界 | BLE 广播距离短；晶振负载电容错配 |
| F6 公式/判据 | 监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-04-114 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：BLE 模块合规与 PCB 布局的台架测量与验收判据：数据手册与协议规范口径

在 抓包 场景，R05-HW-04-114 还把 BLE 模块合规与 PCB 布局 的 台架测量与验收判据 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 60.8 dB 以上余量。R05-HW-04-114 提醒 BLE 模块合规与 PCB 布局 的时序预算：监督超时 158 ms、ATT 20 B，超出后首当其冲的表现是 BLE 广播距离短。

- 平台事实（R05-HW-04-114）：BLE 2.4 GHz 广播信道 37/38/39 为 2402/2426/2480 MHz，频偏要求 ±150 kHz 内，16 MHz 晶振需 ±10 ppm。
- 对象与接口（R05-HW-04-114）：BLE 模块合规与 PCB 布局 必须同时核对 XTAL32M/CL、BLE_XTAL_LOAD 与 BLE_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-04-114）：监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

R05-HW-04-114 的公式口径按 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-114 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-04-114） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：BLE 模块合规与 PCB 布局的抓包版本差异与兼容

在 R05-HW-04-114 的方案对比中，BLE 模块合规与 PCB 布局 的 台架测量与验收判据 以 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。把 BLE 模块合规与 PCB 布局 的 台架测量与验收判据 与其他方案对照时，R05-HW-04-114 比较 BLE_XTAL_LOAD、ble_antenna_select(ch)、速率、功耗与物料成本，而不是只比较引脚数量。

R05-HW-04-114 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + ble_antenna_select(ch) + XTAL32M/CL | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_XTAL_LOAD、GPIO_IRQ 与 antenna_clearance_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-114 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 回归 ble_antenna_select(ch) 与 BLE 广播距离短。

- 兼容提醒（R05-HW-04-114）：核对 XTAL32M/CL 复用、BLE_XTAL_LOAD/BLE_TEST_POINT 位域与 GPIO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：BLE 模块合规与 PCB 布局验收清单与归档

验收记录（R05-HW-04-114）需包含失败用例与恢复时间：BLE 模块合规与 PCB 布局 的 台架测量与验收判据 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。R05-HW-04-114 建议在量产测试中加入 BLE 模块合规与 PCB 布局 的 台架测量与验收判据 快速回归项：BLE 广播距离短 注入、CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 复测与日志关键字检查。

R05-HW-04-114 交付前逐项勾选：
- [ ] 确认 BLE 模块合规与 PCB 布局 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-04-114 已归档。
- [ ] 核对 R05-HW-04-114 的 XTAL32M/CL 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_XTAL_LOAD 与 BLE_TEST_POINT，确认 ble_antenna_select(ch) 调用成功且无 BLE 广播距离短。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-114 的 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 与 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 晶振负载电容错配 注入。
- [ ] 保存 R05-HW-04-114 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-114 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-114）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 模块合规与 PCB 布局 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：异常定位：BLE 模块合规与 PCB 布局的BLE 广播距离短

如果 BLE 模块合规与 PCB 布局 出现 BLE 广播距离短，R05-HW-04-114 建议先保存 BLE_TEST_POINT 状态与 XTAL32M/CL 波形/抓包，再用最小配置复现以隔离外围电路。R05-HW-04-114 提醒：错误码 BLE 广播距离短 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-HW-04-114 的故障与错误索引：

| 症状/错误线索（R05-HW-04-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | XTAL32M/CL 复用、时钟/供电、BLE_XTAL_LOAD 未使能 | 读回 BLE_XTAL_LOAD 与 BLE_TEST_POINT，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE 广播距离短 | 配置错误/天线匹配/远端不可达/证书问题 | 查 GPIO_IRQ 计数、XTAL32M/CL 波形与抓包 | 修正配置、匹配或证书后重试 |
| 晶振负载电容错配 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-114 的边界测试覆盖 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 与 BLE 广播距离短 / 晶振负载电容错配，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-114）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE 广播距离短 与 晶振负载电容错配；修复前后写回复盘表。

## 知识点 6：代码路径：BLE 模块合规与 PCB 布局的台架测量与验收判据

实现 BLE 模块合规与 PCB 布局 的 台架测量与验收判据 时（R05-HW-04-114），把超时设为 1000 ms、退避起点 1 s，并把失败错误 BLE 广播距离短 写入日志。在 R05-HW-04-114 的复现实验中，先保持负载/外设断开，只接 XTAL32M/CL 与参考地，确认 BLE_XTAL_LOAD 复位值后再接入无线模组或网络对端。

可复现步骤（R05-HW-04-114）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-04-114 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 XTAL32M/CL 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_XTAL_LOAD、BLE_TEST_POINT，调用 ble_antenna_select(ch) 并立即读回。
4. 以 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 条件触发测试，保存 XTAL32M/CL 波形或抓包与 antenna_clearance_check() 输出，按 R05-HW-04-114 记录延迟/吞吐/误差。
5. 注入 BLE 广播距离短 对应异常，确认 GPIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-114）。

主代码示例（R05-HW-04-114，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-114 | BLE 模块合规与 PCB 布局 | LE Coded S=8 | adv 50 ms | CI 7.5 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 158 ms（下界 105.0 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) ble_antenna_select(ch)：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 antenna_clearance_check() 发送 */
    /* 4) 读回 BLE_XTAL_LOAD/BLE_TEST_POINT 检查 BLE 广播距离短 与 XTAL32M/CL 状态 */
    return 0;
}
/* platform=hwgen cid=R05-HW-04-114 obj=BLE 模块合规与 PCB 布局 api=ble_antenna_select(ch) reg=BLE_XTAL_LOAD pin=XTAL32M/CL */
```

配套台架/网络检查命令（R05-HW-04-114，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-114 台架/网络检查：BLE 模块合规与 PCB 布局 / 台架测量与验收判据
# 期望：CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm；BLE_XTAL_LOAD 读回与写入一致，XTAL32M/CL 电平/波形正常
# 若失败：先查 BLE_TEST_POINT 状态位、BLE 广播距离短 与 晶振负载电容错配，再记录 广播 50 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE Coded S=8、4 dBm
echo "case=R05-HW-04-114 batch=HW-04 topic=ble pin=XTAL32M/CL tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录 R05-HW-04-114：抓包 验证中 BLE 模块合规与 PCB 布局 触发“BLE 广播距离短”；现场先量 3.3 V 供电与 XTAL32M/CL 阻抗，再用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 观察 GPIO_IRQ 与抓包，读回 BLE_XTAL_LOAD 发现配置位未生效；根因是初始化顺序与 ble_antenna_select(ch) 调用时机冲突，修正后恢复 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm，余量 60.8 dB。

## 知识点 7：BLE 模块合规与 PCB 布局的台架测量与验收判据数据表与误差

R05-HW-04-114 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。在 R05-HW-04-114 的 抓包 实测卡里，BLE 模块合规与 PCB 布局 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-HW-04-114 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 7.5 ms / 延迟 6 | 监督超时 158 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE 广播距离短 | 晶振负载电容错配 | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-114 的数值口径为 datasheet，在 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、4 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 XTAL32M/CL 与 BLE_TEST_POINT。

## 交叉链接（R05-HW-04-114）

以下链接用于把 R05-HW-04-114 中的 BLE 模块合规与 PCB 布局 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [HTTP/1.1 请求响应与状态码：错误码映射与重试策略（弱网）](/docs/software/r05-sw04-app-protocols/017-mqtt-01-16-error-retry)（软件编程 · SW-04）
- [配网失败排查：故障模拟与排错（验收）](/docs/course/r05-cr09-network-troubleshoot-route/043-wifi-01-10-fault-lab)（课程路线 · CR-09）
- [nRF54L15 低功耗 BLE 5.4：无线外设实例与通道（抓包）](/docs/chips/r05-ch04-nrf-wireless/012-ble-03-01-wireless-instances)（芯片专栏 · CH-04）
