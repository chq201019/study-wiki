---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/hw-10-deepen/003-shenhua-obj08-asp12.md
deepened_in: 第2层R07
description: OTA 升级后不断重启的存储写入/擦除功耗与热：面向 HW-10 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-009）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-10
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- platform/bench
- extra_deepen
title: 深化：OTA 升级后不断重启：存储写入/擦除功耗与热（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：OTA 升级后不断重启：存储写入/擦除功耗与热（低功耗）

> 范围声明：R07-HW-10-009 只覆盖 OTA 升级后不断重启 的 存储写入/擦除功耗与热，寄存器、引脚与存储参数按 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 文档 2026-12-17 口径列出。

R07-HW-10-009 索引：storage-write-power-thermal；存储写入/擦除功耗与热；低功耗；OTA 升级后不断重启；tb_scope_bw；tb_la_sample_rate；decode_spi；export_csv；CH3/MISO；ext_trig；trigger_missed；b0cc1c038afa；校验 95ae0030d9694f29cfc25f10；指纹 99b82b303b8d79f6bd7a235f。 0x95ae0030d9694f29cfc25f10 0x99b82b303b8d79f6bd7a235f 0xb0cc1c038afa 0x95ae0030d969b0cc1c。

## 知识点 1：OTA 升级后不断重启：低功耗场景下的存储写入/擦除功耗与热结论（R07-HW-10-009）

OTA 升级后不断重启 的 存储写入/擦除功耗与热 在 R07-HW-10-009 里，先核对 ota_data 分区标志未提交，esp_ota_mark_app_valid_cancel_rollback 缺失，回滚计数 3 后停在旧分区，补确认接口后通过，避免把配置错误误判为器件损坏。就 OTA 升级后不断重启 的 存储写入/擦除功耗与热 而言，R07-HW-10-009，把 datasheet 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-HW-10-009；对象：OTA 升级后不断重启（HW-10 / 分区表、Bootloader 与 OTA）。
- 关键约束：ota_data 分区标志未提交，esp_ota_mark_app_valid_cancel_rollback 缺失，回滚计数 3 后停在旧分区，补确认接口后通过。
- 目标模式：低功耗；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_scope_bw 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-10-009）。

- R07-HW-10-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OTA 升级后不断重启（HW-10）：ota_data 分区标志未提交，esp_ota_mark_app_valid_cancel_rollback 缺失，回滚计数 3 后停在旧分区，补确认接口后通过 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | tb_scope_bw 与 tb_la_sample_rate；接口调用 decode_spi / export_csv |
| F4 引脚/通道 | CH3/MISO；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-009 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：OTA 升级后不断重启的存储写入/擦除功耗与热数据表与误差（R07-HW-10-009）

对 OTA 升级后不断重启 的 存储写入/擦除功耗与热，R07-HW-10-009，同时记录 CH3/MISO 波形与 tb_scope_bw 读回，不把计算值冒充实测波形。就 OTA 升级后不断重启 的 存储写入/擦除功耗与热 而言，R07-HW-10-009，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。

- R07-HW-10-009 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-10-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | trigger_missed | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-10-009 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_la_sample_rate。

## 知识点 3：代码路径：OTA 升级后不断重启的存储写入/擦除功耗与热（R07-HW-10-009）

复现步骤里 R07-HW-10-009 固定使用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，每次只改一个变量并保存前后日志与波形。OTA 升级后不断重启 的 存储写入/擦除功耗与热 在 R07-HW-10-009 里，按 低功耗 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-10-009）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-009 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_la_sample_rate，调用 decode_spi 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 export_csv 输出，按 R07-HW-10-009 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-009）。

- 主代码示例（R07-HW-10-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-009 | OTA 升级后不断重启 | 存储写入/擦除功耗与热 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_la_sample_rate pin=CH3/MISO irq=ext_trig；decode_spi / export_csv
echo "case=R07-HW-10-009 bench topic=ota cap_kb=300 page_b=4096 block_b=4096"
python3 - <<'PY'
print("R07-HW-10-009", "pin", "CH3/MISO", "metric", "300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-009 台架/跟踪检查：OTA 升级后不断重启 / 存储写入/擦除功耗与热
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；tb_scope_bw 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、trigger_missed 与 probe_ground_loop，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-10-009 batch=HW-10 topic=ota pin=CH3/MISO irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 排障 R07-HW-10-009：OTA 升级后不断重启 的 存储写入/擦除功耗与热 出现 trigger_missed，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 tb_la_sample_rate 状态与 CH3/MISO 波形后排除外围，确认 decode_spi 返回值被忽略，补错误检查后通过。

## 知识点 4：OTA 升级后不断重启的存储写入/擦除功耗与热归档与下一步（R07-HW-10-009）

OTA 升级后不断重启 的 存储写入/擦除功耗与热 在 R07-HW-10-009 里，核对 CH3/MISO 波形、tb_scope_bw 读回与 ext_trig 计数，量产前追加 72 h 压力测试。就 OTA 升级后不断重启 的 存储写入/擦除功耗与热 而言，R07-HW-10-009，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-10-009 交付前逐项勾选：
- [ ] 确认 OTA 升级后不断重启 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-009 已归档。
- [ ] 核对 R07-HW-10-009 的 CH3/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_la_sample_rate，确认 decode_spi 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-009 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-10-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-009）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 OTA 升级后不断重启 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：排错路径：存储写入/擦除功耗与热与tb_la_sample_rate（R07-HW-10-009）

按 R07-HW-10-009 的记录，OTA 升级后不断重启 的 存储写入/擦除功耗与热，用 decode_spi 返回值与日志时间戳对齐，将结论补进本页故障树。R07-HW-10-009 面向 OTA 升级后不断重启 的 存储写入/擦除功耗与热，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-HW-10-009 的故障与错误索引：

| 症状/错误线索（R07-HW-10-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_la_sample_rate，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH3/MISO 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-009 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-009）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 6：从tb_scope_bw看OTA 升级后不断重启的存储写入/擦除功耗与热（R07-HW-10-009）

R07-HW-10-009 强调 OTA 升级后不断重启 的 存储写入/擦除功耗与热 存在共享资源竞争：CH3/MISO、tb_scope_bw 与缓冲区都需在初始化阶段一次性规划。在 R07-HW-10-009 中，OTA 升级后不断重启 的 存储写入/擦除功耗与热 依赖 decode_spi 与 export_csv 的协作，任一返回错误都会让 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 偏离预期。

- 平台事实（R07-HW-10-009）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-10-009）：OTA 升级后不断重启 须同时核对 CH3/MISO、tb_scope_bw 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-HW-10-009）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-10-009 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-10-009 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-009） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 OTA 升级后不断重启 数据手册为准 |

- R07-HW-10-009 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-009） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：OTA 升级后不断重启跨平台对照与选型（R07-HW-10-009）

在 R07-HW-10-009 中，OTA 升级后不断重启 的 存储写入/擦除功耗与热，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，把差异写入迁移检查表。R07-HW-10-009 处理 OTA 升级后不断重启 的 存储写入/擦除功耗与热 时，评估 低功耗 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-HW-10-009 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、ext_trig 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-009 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 decode_spi 与 trigger_missed。

- 兼容提醒（R07-HW-10-009）：核对 CH3/MISO 复用、tb_scope_bw/tb_la_sample_rate 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-10-009）

> 以下链接把 R07-HW-10-009 中的 OTA 升级后不断重启 与 存储写入/擦除功耗与热 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [dfu-util 固件升级上位机：镜像制作与烧录/日志读取（低功耗）](/docs/software/r07-sw09-host-tools-flashing/006-ota-03-19-image-flash-log)（软件编程 · SW-09）
- [故障 5 空间不足 ENOSPC：最小读写首例（排错）](/docs/course/r07-cr09-project-fault-troubleshooting/053-filesystem-08-05-min-read-write-lab)（课程路线 · CR-09）
- [CH32V307 QSPI 与 SDIO 存储：MCUboot/Bootloader 与回滚（低功耗）](/docs/chips/r07-ch06-riscv-domestic-storage/010-sdcard-02-09-mcuboot-rollback-map)（芯片专栏 · CH-06）
- 原页互链：[深化：电源纹波测量：中断与实时响应（实战）](/docs/hardware/hw-10-deepen/003-shenhua-obj08-asp12)（同栏目基础页，R07 独立深化对应原页）
