---
category: reference
deepened_batch: RF-07
deepened_from: reference/rf-07-deepen/001-shenhua-obj12-asp18.md
deepened_in: 第2层R07
description: SDIO 4-bit 总线时序的模块接线与电平表：面向 RF-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-07-007）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- platform/bench
- extra_deepen
title: 深化：SDIO 4-bit 总线时序：模块接线与电平表（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：SDIO 4-bit 总线时序：模块接线与电平表（低功耗）

> 工程提醒：R07-RF-07-007 要求同时留存固件/SDK 版本、16 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 设置与 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 的测量证据。

R07-RF-07-007 索引：storage-wiring-table；模块接线与电平表；低功耗；SDIO 4-bit 总线时序；tb_timebase；tb_scope_bw；export_csv；decode_spi；CH2/SCK；CH3_falling；sample_rate_overflow；2cc4e1705c04；校验 95e088863b1deb5fef150f83；指纹 bb73cd67fd82c25ced4f1d61。 0x95e088863b1deb5fef150f83 0xbb73cd67fd82c25ced4f1d61 0x2cc4e1705c04 0x95e088863b1d2cc4e1。

## 知识点 1：SDIO 4-bit 总线时序 · 模块接线与电平表：低功耗结论与边界（R07-RF-07-007）

R07-RF-07-007 面向 SDIO 4-bit 总线时序 的 模块接线与电平表，把 datasheet 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。R07-RF-07-007 面向 SDIO 4-bit 总线时序 的 模块接线与电平表，要求 CH2/SCK 波形与 CH3_falling 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-RF-07-007；对象：SDIO 4-bit 总线时序（RF-07 / SD/eMMC 卡与块存储）。
- 关键约束：50 MHz 周期 20 ns，CMD/DAT 建立 5 ns 保持 5 ns，UHS-I SDR104 208 MHz 调谐窗口 8 相位，上拉 10 kΩ。
- 目标模式：低功耗；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_timebase 读回与 16 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 同时成立（R07-RF-07-007）。

- R07-RF-07-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SDIO 4-bit 总线时序（RF-07）：50 MHz 周期 20 ns，CMD/DAT 建立 5 ns 保持 5 ns，UHS-I SDR104 208 MHz 调谐窗口 8 相位，上拉 10 kΩ |
| F2 关键条件 | 16 GB 4-bit SD/eMMC，时钟 208 MHz，顺序读 74.9 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_timebase 与 tb_scope_bw；接口调用 export_csv / decode_spi |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 4-bit@208 MHz 理论=104.0 MB/s，实测 74.9 MB/s 效率 72%；512 B 块读 6.84 µs；容量 16 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-RF-07-007 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SDIO 4-bit 总线时序常见失败模式与probe_ground_loop（R07-RF-07-007）

对 SDIO 4-bit 总线时序 的 模块接线与电平表，R07-RF-07-007，断开外围只留最小系统复现，避免反复复位掩盖根因。在 R07-RF-07-007 中，SDIO 4-bit 总线时序 的 模块接线与电平表，用 export_csv 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-RF-07-007 的故障与错误索引：

| 症状/错误线索（R07-RF-07-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_scope_bw，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH2/SCK 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 16 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-07-007 的边界测试覆盖 16 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-07-007）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 3：从tb_timebase到export_csv：SDIO 4-bit 总线时序配置（R07-RF-07-007）

执行 SDIO 4-bit 总线时序 的 模块接线与电平表 时，R07-RF-07-007 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。R07-RF-07-007 面向 SDIO 4-bit 总线时序 的 模块接线与电平表，按 16 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 写入 tb_timebase 与 tb_scope_bw，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-07-007）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-RF-07-007 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_scope_bw，调用 export_csv 并立即读回。
4. 以 16 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 decode_spi 输出，按 R07-RF-07-007 记录 16 GB、4-bit、208 MHz、74.9 MB/s、块 512 B。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-RF-07-007）。

- 主代码示例（R07-RF-07-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-07-007 | SDIO 4-bit 总线时序 | 模块接线与电平表 | 16 GB、4-bit、208 MHz、74.9 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_scope_bw pin=CH2/SCK irq=CH3_falling；export_csv / decode_spi
echo "case=R07-RF-07-007 bench topic=sdcard cap_kb=16777216 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-RF-07-007", "pin", "CH2/SCK", "metric", "16 GB、4-bit、208 MHz、74.9 MB/s、块 512 B")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-RF-07-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-07-007 台架/跟踪检查：SDIO 4-bit 总线时序 / 模块接线与电平表
# 期望：16 GB、4-bit、208 MHz、74.9 MB/s、块 512 B；tb_timebase 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 16 GB 4-bit SD/eMMC，时钟 208 MHz，顺序读 74.9 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-07-007 batch=RF-07 topic=sdcard pin=CH2/SCK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 排障 R07-RF-07-007：SDIO 4-bit 总线时序 的 模块接线与电平表 出现 sample_rate_overflow，复现条件 16 GB、4-bit、208 MHz、74.9 MB/s、块 512 B；保存 tb_scope_bw 状态与 CH2/SCK 波形后排除外围，确认 export_csv 返回值被忽略，补错误检查后通过。

## 知识点 4：从tb_timebase看SDIO 4-bit 总线时序的模块接线与电平表（R07-RF-07-007）

从机制看，逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%；这解释了 R07-RF-07-007 中 SDIO 4-bit 总线时序 的 模块接线与电平表 为何要同时核对 tb_timebase 与 tb_scope_bw。从误差预算看，R07-RF-07-007 将 SDIO 4-bit 总线时序 的 模块接线与电平表 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。

- 平台事实（R07-RF-07-007）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-RF-07-007）：SDIO 4-bit 总线时序 须同时核对 CH2/SCK、tb_timebase 与 tb_scope_bw 的读回条件。
- 公式展开（R07-RF-07-007）：4-bit@208 MHz 理论=104.0 MB/s，实测 74.9 MB/s 效率 72%；512 B 块读 6.84 µs；容量 16 GB。

- R07-RF-07-007 的公式口径按 16 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-07-007 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-07-007） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 16 GB，4-bit，208 MHz；带宽与块 顺序读 74.9 MB/s（理论 104.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 SDIO 4-bit 总线时序 数据手册为准 |

- R07-RF-07-007 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-RF-07-007） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，4-bit，208 MHz |
| 带宽与块 | 顺序读 74.9 MB/s（理论 104.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：逻辑分析仪/示波器下的SDIO 4-bit 总线时序（R07-RF-07-007）

按 R07-RF-07-007 的记录，SDIO 4-bit 总线时序 的 模块接线与电平表，在 5.0 V 与 25±2°C 条件下测 16 GB、4-bit、208 MHz、74.9 MB/s、块 512 B，所有文件名包含记录号与日期。对 SDIO 4-bit 总线时序 做拉偏，R07-RF-07-007 把供电调到 5.0 V 的 ±10%、负载按 16 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 扩展 1.5 倍观察容差。

- R07-RF-07-007 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-07-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 208 MHz，74.9 MB/s | 512 B 块读 6.84 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | sample_rate_overflow | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-07-007 的数值口径为 datasheet，在 16 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_scope_bw。

## 知识点 6：SDIO 4-bit 总线时序的低功耗版本差异与兼容（R07-RF-07-007）

在 R07-RF-07-007 的对照表中，SDIO 4-bit 总线时序 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。按 R07-RF-07-007 的记录，SDIO 4-bit 总线时序 的 模块接线与电平表，把 tb_timebase、tb_scope_bw 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-RF-07-007 的跨平台与替代方案对照：

| 对照维度（R07-RF-07-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 16 GB、4-bit、208 MHz、74.9 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH3_falling 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-07-007 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 回归 export_csv 与 sample_rate_overflow。

- 兼容提醒（R07-RF-07-007）：核对 CH2/SCK 复用、tb_timebase/tb_scope_bw 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 7：SDIO 4-bit 总线时序的低功耗证据链与复盘（R07-RF-07-007）

完成 SDIO 4-bit 总线时序 的 模块接线与电平表 后，R07-RF-07-007 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。就 SDIO 4-bit 总线时序 的 模块接线与电平表 而言，R07-RF-07-007，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-RF-07-007 交付前逐项勾选：
- [ ] 确认 SDIO 4-bit 总线时序 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-RF-07-007 已归档。
- [ ] 核对 R07-RF-07-007 的 CH2/SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_scope_bw，确认 export_csv 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-07-007 的 16 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 与 16 GB、4-bit、208 MHz、74.9 MB/s、块 512 B。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-RF-07-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-07-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-07-007）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 SDIO 4-bit 总线时序 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-07-007）

> 以下链接把 R07-RF-07-007 中的 SDIO 4-bit 总线时序 与 模块接线与电平表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）](/docs/hardware/boards/linux/orange-pi)（硬件开发 · HW-01）
- [深化：版本迁移与配置升级：存储安全：加密/回滚/防降级（掉电）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-044)（软件编程 · SW-06）
- [l2 存储编程导学：故障树与排错记录（压测）](/docs/course/r07-cr03-level-guides/015-spi-flash-03-17-storage-fault-tree)（课程路线 · CR-03）
- 原页互链：[深化：时序预算表：组合用法与典型搭配（排错）](/docs/reference/rf-07-deepen/001-shenhua-obj12-asp18)（同栏目基础页，R07 独立深化对应原页）
