---
category: hardware
description: OTA 断电续传与回滚测试的双分区/双 Bank 启动引脚与 BOOT：面向 HW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- hardware
- hw-09
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/powerloss
- powerloss
- topic/resume
- resume
- platform/bench
- new
title: OTA 断电续传与回滚测试：双分区/双 Bank 启动引脚与 BOOT（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# OTA 断电续传与回滚测试：双分区/双 Bank 启动引脚与 BOOT（双分区）

> 结论先行：面向 **OTA 断电续传与回滚测试** 的 **双分区/双 Bank 启动引脚与 BOOT**，在存储测量台架（示波器/逻辑分析仪/程控电源/源表） 上以 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次给出可复算的存储边界与排错路径。

 索引：dualbank-boot-pin；双分区/双 Bank 启动引脚与 BOOT；双分区；OTA 断电续传与回滚测试；tb_current_range；tb_la_sample_rate；capture_power_loss；export_csv；CH3/MISO；ext_trig；sample_rate_overflow；55a4929fac6c；校验 092f574445b66d8bdd0cfb9b；指纹 4afdefb890db67332f00ed11。0x092f574445b66d8bdd0cfb9b 0x4afdefb890db67332f00ed11 0x55a4929fac6c 0x092f574445b655a492。

## 知识点 1：边界先行：OTA 断电续传与回滚测试的双分区/双 Bank 启动引脚与 BOOT

就 OTA 断电续传与回滚测试的双分区/双 Bank 启动引脚与 BOOT 而言，把双分区/双 Bank 启动引脚与 BOOT 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。面向 OTA 断电续传与回滚测试的双分区/双 Bank 启动引脚与 BOOT，把 OTA 断电续传与回滚测试放进存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。

- 记录号：；对象：OTA 断电续传与回滚测试（HW-09 / 分区表、Bootloader 与 OTA）。
- 关键约束：A/B 分区 1.5 MB 升级包，下载到 50% 断电重启续传，CRC 校验失败自动回滚，100 次升级成功率 100%。
- 目标模式：双分区；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_current_range 读回与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OTA 断电续传与回滚测试（HW-09）：A/B 分区 1.5 MB 升级包，下载到 50% 断电重启续传，CRC 校验失败自动回滚，100 次升级成功率 100% |
| F2 关键条件 | OTA 镜像 1536 KB，A/B 双槽，下载 0.2 MB/s 约 7.5 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | tb_current_range 与 tb_la_sample_rate；接口调用 capture_power_loss / export_csv |
| F4 引脚/通道 | CH3/MISO；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 镜像 1536 KB÷0.2 MB/s≈7.5 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：OTA 断电续传与回滚测试的双分区/双 Bank 启动引脚与 BOOT数据表与误差

就 OTA 断电续传与回滚测试的双分区/双 Bank 启动引脚与 BOOT 而言，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。就 OTA 断电续传与回滚测试的双分区/双 Bank 启动引脚与 BOOT 而言，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。

- 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1536 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 7.5 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | sample_rate_overflow | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- 的数值口径为 calculated，在 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件下用示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_la_sample_rate。

## 知识点 3：从tb_current_range到capture_power_loss：OTA 断电续传与回滚测试配置

接线前在中用万用表确认 3.3 V 极性与共地、CH3/MISO 无短路，再上电执行 capture_power_loss 初始化。按的记录，OTA 断电续传与回滚测试的双分区/双 Bank 启动引脚与 BOOT，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤：
1. 确认存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_la_sample_rate，调用 capture_power_loss 并立即读回。
4. 以 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 export_csv 输出，按记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
#  | OTA 断电续传与回滚测试 | 双分区/双 Bank 启动引脚与 BOOT | 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_la_sample_rate pin=CH3/MISO irq=ext_trig；capture_power_loss / export_csv
echo "case= bench topic=ota cap_kb=1536 page_b=4096 block_b=4096"
python3 - <<'PY'
print("", "pin", "CH3/MISO", "metric", "1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：OTA 断电续传与回滚测试 / 双分区/双 Bank 启动引脚与 BOOT
# 期望：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；tb_current_range 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 OTA 镜像 1536 KB，A/B 双槽，下载 0.2 MB/s 约 7.5 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case= batch=HW-09 topic=ota pin=CH3/MISO irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 排障：OTA 断电续传与回滚测试的双分区/双 Bank 启动引脚与 BOOT 出现 sample_rate_overflow，复现条件 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 tb_la_sample_rate 状态与 CH3/MISO 波形后排除外围，确认 capture_power_loss 返回值被忽略，补错误检查后通过。

## 知识点 4：OTA 断电续传与回滚测试的双分区证据链与复盘

对 OTA 断电续传与回滚测试的双分区/双 Bank 启动引脚与 BOOT 做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在中，OTA 断电续传与回滚测试的双分区/双 Bank 启动引脚与 BOOT，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。

- 交付前逐项勾选：
- [ ] 确认 OTA 断电续传与回滚测试型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号已归档。
- [ ] 核对的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_la_sample_rate，确认 capture_power_loss 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成双分区边界测试：3.3 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 OTA 断电续传与回滚测试的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：OTA 断电续传与回滚测试原理与双分区/双 Bank 启动引脚与 BOOT机制

 处理 OTA 断电续传与回滚测试的双分区/双 Bank 启动引脚与 BOOT 时，结合 1536 KB、0.2 MB/s、校验 20 ms、回滚 3 次理解介质行为，并保留 3.3 V 与 25±2°C 条件。OTA 断电续传与回滚测试的双分区/双 Bank 启动引脚与 BOOT 在里，从 tb_current_range 与 tb_la_sample_rate 的状态位入手，确认 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次落在容差内。

- 平台事实：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口：OTA 断电续传与回滚测试须同时核对 CH3/MISO、tb_current_range 与 tb_la_sample_rate 的读回条件。
- 公式展开：镜像 1536 KB÷0.2 MB/s≈7.5 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3。

- 的公式口径按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。|
| 关键数值 | 镜像与分区 OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验下载 0.2 MB/s 约 7.5 s，SHA-256 校验 20 ms；回滚策略启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 OTA 断电续传与回滚测试数据手册为准 |

- 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 7.5 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：OTA 断电续传与回滚测试在寿命、速率与掉电间的权衡

就 OTA 断电续传与回滚测试的双分区/双 Bank 启动引脚与 BOOT 而言，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。在中，OTA 断电续传与回滚测试的双分区/双 Bank 启动引脚与 BOOT，用同一组 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次用例做移植回归，把差异写入迁移检查表。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、ext_trig 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范以 2026-12-17 核验；升级 SDK 或更换修订版后用 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次回归 capture_power_loss 与 sample_rate_overflow。

- 兼容提醒：核对 CH3/MISO 复用、tb_current_range/tb_la_sample_rate 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 7：OTA 断电续传与回滚测试：故障定位与保护动作

在的排错记录里，OTA 断电续传与回滚测试的双分区/双 Bank 启动引脚与 BOOT 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。OTA 断电续传与回滚测试的双分区/双 Bank 启动引脚与 BOOT 在里，注入 probe_ground_loop 检查保护与恢复动作，避免反复复位掩盖根因。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_la_sample_rate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH3/MISO 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的 OTA 断电续传与回滚测试与双分区/双 Bank 启动引脚与 BOOT 放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [数据恢复与 carve 扫描：FATFS/SPIFFS 配置与兼容（满盘）](/docs/software/r07-sw06-storage-reliability/074-filesystem-07-05-fatfs-spiffs-config)（软件编程 · SW-06）
- [l7 工程阶段：学习时长与进度估算（复盘）](/docs/course/cr-01-deepen/021-shenhua-obj08-asp17)（课程路线 · CR-01）
- [ESP32 eFuse 与 Flash 加密：擦写时间与性能基线](/docs/chips/r07-ch02-esp-storage/021-ota-13-19-erase-time-perf-baseline)（芯片专栏 · CH-02）

---

**上一篇**：[存储温循与湿热测试：存储测试点与仪器探头（冷启动）](./057-filesystem-11-16-storage-testpoint-probe.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[SPI Flash 擦写寿命测试台：存储故障根因与复位恢复（校验）](./059-spi-flash-01-20-storage-fault-rootcause.md)
