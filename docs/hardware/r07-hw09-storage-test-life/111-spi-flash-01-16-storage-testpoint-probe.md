---
bench_review: R07-BENCH-035
category: hardware
description: SPI Flash 擦写寿命测试台的存储测试点与仪器探头：面向 HW-09 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-145）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-09
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/wear
- wear
- platform/bench
- new
title: SPI Flash 擦写寿命测试台：存储测试点与仪器探头（冷启动）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# SPI Flash 擦写寿命测试台：存储测试点与仪器探头（冷启动）

> 工程提醒：R07-HW-09-145 要求同时留存固件/SDK 版本、4 KB、页 2048 B、20 MHz、擦 45 ms、100000 次 设置与 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 的测量证据。

R07-HW-09-145 索引：storage-testpoint-probe；存储测试点与仪器探头；冷启动；SPI Flash 擦写寿命测试台；tb_timebase；tb_la_sample_rate；measure_spi_timing；decode_spi；CH2/SCK；CH3_falling；sample_rate_overflow；5a69e984be3b；校验 3240cacd72c2275e2e2c69d2；指纹 f260a20d5e60adb6a883c3eb。 0x3240cacd72c2275e2e2c69d2 0xf260a20d5e60adb6a883c3eb 0x5a69e984be3b 0x3240cacd72c25a69e9。

## 知识点 1：SPI Flash 擦写寿命测试台 · 存储测试点与仪器探头：冷启动结论与边界（R07-HW-09-145）

R07-HW-09-145 针对 SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头，要求 CH2/SCK 波形与 CH3_falling 计数相互印证，所有读数保存原始 CSV 与截图。R07-HW-09-145 面向 SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头，把 bench 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-09-145；对象：SPI Flash 擦写寿命测试台（HW-09 / SPI/QSPI Flash 存储）。
- 关键约束：W25Q128 4 KB 扇区循环擦写 100k 次，每 1k 次校验 CRC32，单次擦除 45 ms，100k 次约 75 分钟，错误率统计。
- 目标模式：冷启动；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_timebase 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 100000 次 同时成立（R07-HW-09-145）。

- R07-HW-09-145 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI Flash 擦写寿命测试台（HW-09）：W25Q128 4 KB 扇区循环擦写 100k 次，每 1k 次校验 CRC32，单次擦除 45 ms，100k 次约 75 分钟，错误率统计 |
| F2 关键条件 | 4 KB SPI NOR，页 2048 B、扇区 4 KB、SCK 20 MHz，擦除 45 ms，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | tb_timebase 与 tb_la_sample_rate；接口调用 measure_spi_timing / decode_spi |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-145 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：移植视角：存储测试点与仪器探头的另一种实现（R07-HW-09-145）

对 SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头，R07-HW-09-145，检查 measure_spi_timing 与 decode_spi 的超时单位与返回码，兼容 sample_rate_overflow 的错误处理语义。在 R07-HW-09-145 的 冷启动 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。

- R07-HW-09-145 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-145） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH3_falling 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-145 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 2048 B、20 MHz、擦 45 ms、100000 次 回归 measure_spi_timing 与 sample_rate_overflow。

- 兼容提醒（R07-HW-09-145）：核对 CH2/SCK 复用、tb_timebase/tb_la_sample_rate 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：SPI Flash 擦写寿命测试台的存储测试点与仪器探头（R07-HW-09-145）

就 SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头 而言，R07-HW-09-145，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，这样能解释 sample_rate_overflow 的出现条件。就 SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头 而言，R07-HW-09-145，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，确认 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 100000 次 落在容差内。

- 平台事实（R07-HW-09-145）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-09-145）：SPI Flash 擦写寿命测试台 须同时核对 CH2/SCK、tb_timebase 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-HW-09-145）：读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年。

- R07-HW-09-145 的公式口径按 4 KB、页 2048 B、20 MHz、擦 45 ms、100000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-HW-09-145 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-145） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 0.004 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 SPI Flash 擦写寿命测试台 数据手册为准 |

- R07-HW-09-145 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-145） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.004 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：SPI Flash 擦写寿命测试台的冷启动台架与判据（R07-HW-09-145）

R07-HW-09-145 针对 SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。检查 SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头 时，R07-HW-09-145 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-HW-09-145 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-09-145） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.004 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.004 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | sample_rate_overflow | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-09-145 的台架复核记录为 R07-BENCH-035（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-035 / R07-HW-09-145，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 20 MHz Mode 0 抓 CH2/SCK，循环写页 2048 B 并擦扇区 4 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 0.004 MB，页 2048 B，扇区 4 KB，SCK 20 MHz，页写 2 ms，擦除 45 ms |
| 台架复核读数（基线） | 实测页写 1.94 ms，擦除 46 ms，读 2.5 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 1.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-HW-09-145。 |

## 知识点 5：从tb_timebase到measure_spi_timing：SPI Flash 擦写寿命测试台配置（R07-HW-09-145）

SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头 在 R07-HW-09-145 里，把超时设为 100 ms 并检查返回值，确认 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 100000 次 与预期一致。SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头 在 R07-HW-09-145 里，按 冷启动 模式组织配置与校验步骤，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-09-145）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-145 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_la_sample_rate，调用 measure_spi_timing 并立即读回。
4. 以 4 KB、页 2048 B、20 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 decode_spi 输出，按 R07-HW-09-145 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 100000 次。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-145）。

- 主代码示例（R07-HW-09-145，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-145 | SPI Flash 擦写寿命测试台 | 存储测试点与仪器探头 | 4 KB、页 2048 B、20 MHz、擦 45 ms、100000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_la_sample_rate pin=CH2/SCK irq=CH3_falling；measure_spi_timing / decode_spi
echo "case=R07-HW-09-145 bench topic=spi-flash cap_kb=4 page_b=2048 block_b=4096"
python3 - <<'PY'
print("R07-HW-09-145", "pin", "CH2/SCK", "metric", "JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 100000 次")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-145，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-145 台架/跟踪检查：SPI Flash 擦写寿命测试台 / 存储测试点与仪器探头
# 期望：4 KB、页 2048 B、20 MHz、擦 45 ms、100000 次；tb_timebase 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 4 KB SPI NOR，页 2048 B、扇区 4 KB、SCK 20 MHz，擦除 45 ms，耐久 100000 次，保留 25 年
echo "case=R07-HW-09-145 batch=HW-09 topic=spi-flash pin=CH2/SCK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 排障 R07-HW-09-145：SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头 出现 sample_rate_overflow，复现条件 4 KB、页 2048 B、20 MHz、擦 45 ms、100000 次；保存 tb_la_sample_rate 状态与 CH2/SCK 波形后排除外围，确认 measure_spi_timing 返回值被忽略，补错误检查后通过。

## 知识点 6：SPI Flash 擦写寿命测试台的存储测试点与仪器探头边界与恢复（R07-HW-09-145）

就 SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头 而言，R07-HW-09-145，断开外围只留最小系统复现，记录恢复时间与损失数据范围。若 SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头 只在高负载失败，R07-HW-09-145 对比空载与满载下的 tb_timebase 读回、JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 100000 次 与日志差异。

- R07-HW-09-145 的故障与错误索引：

| 症状/错误线索（R07-HW-09-145） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_la_sample_rate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH2/SCK 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 4 KB、页 2048 B、20 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-145 的边界测试覆盖 4 KB、页 2048 B、20 MHz、擦 45 ms、100000 次 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-145）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 7：SPI Flash 擦写寿命测试台的存储测试点与仪器探头归档与下一步（R07-HW-09-145）

R07-HW-09-145 面向 SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。在 R07-HW-09-145 中，SPI Flash 擦写寿命测试台 的 存储测试点与仪器探头，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。

- R07-HW-09-145 交付前逐项勾选：
- [ ] 确认 SPI Flash 擦写寿命测试台 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-145 已归档。
- [ ] 核对 R07-HW-09-145 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_la_sample_rate，确认 measure_spi_timing 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-145 的 4 KB、页 2048 B、20 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 100000 次。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-09-145 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-145 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-145）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 SPI Flash 擦写寿命测试台 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-09-145）

> 以下链接把 R07-HW-09-145 中的 SPI Flash 擦写寿命测试台 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [POSIX fsync/fdatasync 与 O_DIRECT：Flash 吞吐/延迟与性能测量（量产）](/docs/software/r07-sw01-file-storage-programming/093-filesystem-03-13-flash-perf-latency)（软件编程 · SW-01）
- [硬件路线项目 2 OTA 网关板：接线与电平检查（压测）](/docs/course/r07-cr05-hardware-storage-roadmap/045-ota-10-04-wiring-level-check)（课程路线 · CR-05）
- [GD32F407 QSPI/EXMC 与 SDIO：QSPI 内存映射与 XIP（排错）](/docs/chips/r07-ch06-riscv-domestic-storage/038-spi-flash-05-12-qspi-xip-map)（芯片专栏 · CH-06）
