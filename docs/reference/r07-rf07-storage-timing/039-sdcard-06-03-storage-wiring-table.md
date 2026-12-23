---
category: reference
description: SDIO 4-bit 总线时序的模块接线与电平表：面向 RF-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
tags:
- reference
- rf-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- platform/bench
- new
title: SDIO 4-bit 总线时序：模块接线与电平表（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SDIO 4-bit 总线时序：模块接线与电平表（清单）

> 实测导向：SDIO 4-bit 总线时序的模块接线与电平表采用 datasheet 口径，数值条件为 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B，禁止把计算值当实测。

 索引：storage-wiring-table；模块接线与电平表；清单；SDIO 4-bit 总线时序；tb_la_sample_rate；tb_timebase；measure_spi_timing；capture_power_loss；CH2/SCK；CH3_falling；probe_ground_loop；4713441d7feb；校验 9a0184c5231c55637b1801bb；指纹 12729ee878511a5b0b7e157d。0x9a0184c5231c55637b1801bb 0x12729ee878511a5b0b7e157d 0x4713441d7feb 0x9a0184c5231c471344。

## 知识点 1：SDIO 4-bit 总线时序 · 模块接线与电平表：清单结论与边界

 面向 SDIO 4-bit 总线时序的模块接线与电平表，把 SDIO 4-bit 总线时序放进存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。按的记录，SDIO 4-bit 总线时序的模块接线与电平表，先固定 CH2/SCK 电平与 tb_la_sample_rate 复位值，与 probe_ground_loop 的恢复路径一并检查。

- 记录号：；对象：SDIO 4-bit 总线时序（RF-07 / SD/eMMC 卡与块存储）。
- 关键约束：50 MHz 周期 20 ns，CMD/DAT 建立 5 ns 保持 5 ns，UHS-I SDR104 208 MHz 调谐窗口 8 相位，上拉 10 kΩ。
- 目标模式：清单；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_la_sample_rate 读回与 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SDIO 4-bit 总线时序（RF-07）：50 MHz 周期 20 ns，CMD/DAT 建立 5 ns 保持 5 ns，UHS-I SDR104 208 MHz 调谐窗口 8 相位，上拉 10 kΩ |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 208 MHz，顺序读 74.9 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_timebase；接口调用 measure_spi_timing / capture_power_loss |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH3_falling |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 4-bit@208 MHz 理论=104.0 MB/s，实测 74.9 MB/s 效率 72%；512 B 块读 6.84 µs；容量 64 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：SDIO 4-bit 总线时序的模块接线与电平表

 处理 SDIO 4-bit 总线时序的模块接线与电平表时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。交付 SDIO 4-bit 总线时序的模块接线与电平表之前，要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- 交付前逐项勾选：
- [ ] 确认 SDIO 4-bit 总线时序型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号已归档。
- [ ] 核对的 CH2/SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_timebase，确认 measure_spi_timing 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 与 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B。
- [ ] 完成清单边界测试：1.8 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 SDIO 4-bit 总线时序的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：逻辑分析仪/示波器下的SDIO 4-bit 总线时序

按的记录，SDIO 4-bit 总线时序的模块接线与电平表，在 1.8 V 与 25±2°C 条件下测 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B，所有文件名包含记录号与日期。面向 SDIO 4-bit 总线时序的模块接线与电平表，在 1.8 V 与 25±2°C 条件下测 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B，所有文件名包含记录号与日期。

- 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 208 MHz，74.9 MB/s | 512 B 块读 6.84 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | probe_ground_loop | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- 的数值口径为 datasheet，在 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 条件下用示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_timebase。

## 知识点 4：移植视角：模块接线与电平表的另一种实现

 处理 SDIO 4-bit 总线时序的模块接线与电平表时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。对 SDIO 4-bit 总线时序的模块接线与电平表，对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、CH3_falling 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 回归 measure_spi_timing 与 probe_ground_loop。

- 兼容提醒：核对 CH2/SCK 复用、tb_la_sample_rate/tb_timebase 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 5：SDIO 4-bit 总线时序原理：模块接线与电平表与tb_timebase

按的记录，SDIO 4-bit 总线时序的模块接线与电平表，从 tb_la_sample_rate 与 tb_timebase 的状态位入手，避免把典型值当作保证值。按的记录，SDIO 4-bit 总线时序的模块接线与电平表，用 CH2/SCK 电平变化解释 CH3_falling 触发，把结论写进 F6 公式行与基线表。

- 平台事实：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口：SDIO 4-bit 总线时序须同时核对 CH2/SCK、tb_la_sample_rate 与 tb_timebase 的读回条件。
- 公式展开：4-bit@208 MHz 理论=104.0 MB/s，实测 74.9 MB/s 效率 72%；512 B 块读 6.84 µs；容量 64 GB。

- 的公式口径按 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。|
| 关键数值 | 容量与总线 64 GB，4-bit，208 MHz；带宽与块顺序读 74.9 MB/s（理论 104.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 SDIO 4-bit 总线时序数据手册为准 |

- 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，208 MHz |
| 带宽与块 | 顺序读 74.9 MB/s（理论 104.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 6：SDIO 4-bit 总线时序接线、配置与代码

执行 SDIO 4-bit 总线时序的模块接线与电平表时，要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。SDIO 4-bit 总线时序的模块接线与电平表在里，检查 CH2/SCK 复用与 1.8 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤：
1. 确认存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_timebase，调用 measure_spi_timing 并立即读回。
4. 以 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 capture_power_loss 输出，按记录 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B。
5. 注入 probe_ground_loop 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
#  | SDIO 4-bit 总线时序 | 模块接线与电平表 | 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_timebase pin=CH2/SCK irq=CH3_falling；measure_spi_timing / capture_power_loss
echo "case= bench topic=sdcard cap_kb=67108864 page_b=512 block_b=512"
python3 - <<'PY'
print("", "pin", "CH2/SCK", "metric", "64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：SDIO 4-bit 总线时序 / 模块接线与电平表
# 期望：64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B；tb_la_sample_rate 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_timebase 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 64 GB 4-bit SD/eMMC，时钟 208 MHz，顺序读 74.9 MB/s，块 512 B，卡检测消抖 20 ms
echo "case= batch=RF-07 topic=sdcard pin=CH2/SCK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 排障：SDIO 4-bit 总线时序的模块接线与电平表出现 probe_ground_loop，复现条件 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B；保存 tb_timebase 状态与 CH2/SCK 波形后排除外围，确认 measure_spi_timing 返回值被忽略，补错误检查后通过。

## 知识点 7：SDIO 4-bit 总线时序故障树与模块接线与电平表错误码

 针对 SDIO 4-bit 总线时序的模块接线与电平表，先查 tb_timebase 状态位与 probe_ground_loop 的触发条件，必要时降低频率或延长超时定位。对 SDIO 4-bit 总线时序的模块接线与电平表，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_timebase，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH2/SCK 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的 SDIO 4-bit 总线时序与模块接线与电平表放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡加长排线与降频：存储故障根因与复位恢复（冷启动）](/docs/hardware/r07-hw04-sd-emmc-hardware/114-sdcard-08-20-storage-fault-rootcause)（硬件开发 · HW-04）
- [DNS 解析：常见错误码与误判（进阶）](/docs/software/sw-04-deepen/012-shenhua-obj18-asp25)（软件编程 · SW-04）
- [l3 Arduino 阶段：学习时长与进度估算（排错）](/docs/course/cr-01-deepen/016-shenhua-obj04-asp17)（课程路线 · CR-01）

---

**上一篇**：[掉电时序与保持时间：掉电/寿命/升级验证清单（长稳）](./038-filesystem-08-13-verify-checklist-table.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[QSPI 四线读 0xEB 时序：时序与数据手册参数表（低功耗）](./040-spi-flash-03-10-timing-datasheet-table.md)
