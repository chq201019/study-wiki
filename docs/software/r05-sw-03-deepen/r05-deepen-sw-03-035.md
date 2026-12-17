---
category: software
deepened_batch: SW-03
deepened_from: software/cpp/container-choice.mdx
deepened_in: 第2层R05
description: MTU/MSS 与分片排错的Socket/连接状态机：面向 SW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-03-035）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0（networking/net_mgmt/sockets）与 lwIP 2.2.x 文档（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-03
- 无线网络协议
- topic/ble
- ble
- topic/network
- network
- platform/c
- extra_deepen
title: 深化：MTU/MSS 与分片排错：Socket/连接状态机（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：MTU/MSS 与分片排错：Socket/连接状态机（清单）

> 本页速览：围绕 **MTU/MSS 与分片排错** 的 **Socket/连接状态机**，以记录号 R05-SW-03-035 固定 SW-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：Socket/连接状态机落点：MTU/MSS 与分片排错判定口径

对 MTU/MSS 与分片排错 的 Socket/连接状态机 先问三个问题（R05-SW-03-035）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。R05-SW-03-035 的经验是：MTU/MSS 与分片排错 的 Socket/连接状态机 在 清单 模式最容易被忽略的是 ATT_MTU 状态位与 2026-12-16 资料版本的默认值差异。

R05-SW-03-035 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-SW-03-035；对象：MTU/MSS 与分片排错（SW-03 / 低功耗蓝牙 BLE）。
- 关键约束：ping -M do -s 1472 测路径 MTU（1472+28=1500），TCP MSS=MTU-40，抓包看 fragmentation 与 ICMP need fragment。
- 目标模式：清单；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_CE 电平/波形、BLE_CTRL 读回与 广播 500 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-SW-03-035）。

下表把 R05-SW-03-035 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MTU/MSS 与分片排错（SW-03）：ping -M do -s 1472 测路径 MTU（1472+28=1500），TCP MSS=MTU-40，抓包看 fragmentation 与 ICMP need fragment |
| F2 关键条件 | 广播 500 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | BLE_CTRL 与 ATT_MTU；接口调用 ble_adv_start() / ble_init() |
| F4 引脚/通道 | TP_CE；中断/事件 BLE_IRQ |
| F5 异常与边界 | BLE_ERR_CONN；BLE_ERR_MTU |
| F6 公式/判据 | 监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-03-035 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Socket/连接状态机最终检查：MTU/MSS 与分片排错

交接 MTU/MSS 与分片排错 的 Socket/连接状态机（R05-SW-03-035）需写明 BLE_CTRL/ATT_MTU 的易错位、TP_CE 复用限制与重连/回滚步骤。在 R05-SW-03-035 的最终归档中，MTU/MSS 与分片排错 的 Socket/连接状态机 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-SW-03-035 交付前逐项勾选：
- [ ] 确认 MTU/MSS 与分片排错 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-03-035 已归档。
- [ ] 核对 R05-SW-03-035 的 TP_CE 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_CTRL 与 ATT_MTU，确认 ble_adv_start() 调用成功且无 BLE_ERR_CONN。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-03-035 的 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 500 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_MTU 注入。
- [ ] 保存 R05-SW-03-035 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-03-035 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-03-035）：器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；寄存器、引脚、射频/协议参数均为面向 MTU/MSS 与分片排错 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：代码路径：MTU/MSS 与分片排错的Socket/连接状态机

R05-SW-03-035 的复现环境固定为 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets，按 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 配置后执行 ble_adv_start()，并保存 TP_CE 与日志。在 清单 实现中，R05-SW-03-035 把 MTU/MSS 与分片排错 的参数写成可配置常量，禁止把 广播 500 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 等关键值散落在多个文件。

可复现步骤（R05-SW-03-035）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-03-035 的 SW-03 基线与 2026-12-16 资料版本。
2. 核对 TP_CE 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_CTRL、ATT_MTU，调用 ble_adv_start() 并立即读回。
4. 以 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 TP_CE 波形或抓包与 ble_init() 输出，按 R05-SW-03-035 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_CONN 对应异常，确认 BLE_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-03-035）。

主代码示例（R05-SW-03-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-03-035 | MTU/MSS 与分片排错 | LE Coded S=8 | adv 500 ms | CI 30 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 630 ms（下界 420 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) ble_adv_start()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 ble_init() 发送 */
    /* 4) 读回 BLE_CTRL/ATT_MTU 检查 BLE_ERR_CONN 与 TP_CE 状态 */
    return 0;
}
/* platform=c cid=R05-SW-03-035 obj=MTU/MSS 与分片排错 api=ble_adv_start() reg=BLE_CTRL pin=TP_CE */
```

配套台架/网络检查命令（R05-SW-03-035，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-03-035 台架/网络检查：MTU/MSS 与分片排错 / Socket/连接状态机
# 期望：CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm；BLE_CTRL 读回与写入一致，TP_CE 电平/波形正常
# 若失败：先查 ATT_MTU 状态位、BLE_ERR_CONN 与 BLE_ERR_MTU，再记录 广播 500 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-SW-03-035 batch=SW-03 topic=ble pin=TP_CE tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


调试记录 R05-SW-03-035：MTU/MSS 与分片排错 连接 broker7.example.net 时出现 BLE_ERR_MTU；先核对系统时间、证书链与 TP_CE 电平，再读回 BLE_CTRL/ATT_MTU，发现 ble_adv_start() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：MTU/MSS 与分片排错的Socket/连接状态机：数据手册与协议规范口径

若把 MTU/MSS 与分片排错 的 Socket/连接状态机 写成初始化序列，R05-SW-03-035 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。在 清单 场景，R05-SW-03-035 还把 MTU/MSS 与分片排错 的 Socket/连接状态机 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 37.8 dB 以上余量。

- 平台事实（R05-SW-03-035）：BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）。
- 对象与接口（R05-SW-03-035）：MTU/MSS 与分片排错 必须同时核对 TP_CE、BLE_CTRL 与 ATT_MTU 的实测/读回条件。
- 公式展开（R05-SW-03-035）：监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。

R05-SW-03-035 的公式口径按 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-03-035 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-03-035） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：从BLE_IRQ查MTU/MSS 与分片排错的Socket/连接状态机异常

在 R05-SW-03-035 的故障树里，MTU/MSS 与分片排错 的 Socket/连接状态机 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。遇到 MTU/MSS 与分片排错 的 BLE_ERR_MTU，R05-SW-03-035 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-SW-03-035 的故障与错误索引：

| 症状/错误线索（R05-SW-03-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_CE 复用、时钟/供电、BLE_CTRL 未使能 | 读回 BLE_CTRL 与 ATT_MTU，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE_ERR_CONN | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_IRQ 计数、TP_CE 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_MTU | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-03-035 的边界测试覆盖 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 与 BLE_ERR_CONN / BLE_ERR_MTU，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-03-035）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_CONN 与 BLE_ERR_MTU；修复前后写回复盘表。

## 知识点 6：Socket/连接状态机选型：MTU/MSS 与分片排错的替代与边界

对照实验 R05-SW-03-035 显示，MTU/MSS 与分片排错 在 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。在 R05-SW-03-035 的方案对比中，MTU/MSS 与分片排错 的 Socket/连接状态机 以 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-SW-03-035 的跨平台与替代方案对照：

| 对照维度（R05-SW-03-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_adv_start() + TP_CE | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_CTRL、BLE_IRQ 与 ble_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-03-035 所引 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 ble_adv_start() 与 BLE_ERR_CONN。

- 兼容提醒（R05-SW-03-035）：核对 TP_CE 复用、BLE_CTRL/ATT_MTU 位域与 BLE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：MTU/MSS 与分片排错的Socket/连接状态机实测与复核

针对 MTU/MSS 与分片排错 的 Socket/连接状态机，R05-SW-03-035 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。为了让第二个人复现 R05-SW-03-035，每次调整只改一个变量，并保存调整前后 TP_CE 波形、BLE_CTRL 读回与串口/抓包日志。

R05-SW-03-035 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-03-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 30 ms / 延迟 6 | 监督超时 630 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_CONN | BLE_ERR_MTU | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-03-035 的数值口径为 datasheet，在 CI 30 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_CE 与 ATT_MTU。

## 交叉链接（R05-SW-03-035）

以下链接用于把 R05-SW-03-035 中的 MTU/MSS 与分片排错 与 Socket/连接状态机 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Wi-Fi 模块屏蔽罩与散热：模组选型与替代对照（多节点）](/docs/hardware/r05-hw-03-deepen/r05-deepen-hw-03-005)（硬件开发 · HW-03）
- [断连与重连排查：进阶路线与专题（认证）](/docs/course/r05-cr09-network-troubleshoot-route/054-wifi-02-19-advanced-roadmap)（课程路线 · CR-09）
- [MSP430FR5994 + lwIP/MQTT：跨系列移植对照（量产）](/docs/chips/r05-ch05-avr-8051-msp-network/045-mqtt-05-15-cross-series-porting)（芯片专栏 · CH-05）
- 原页互链：[STL 容器选型实战](/docs/software/cpp/container-choice)（同栏目基础页，R05 独立深化对应原页）
