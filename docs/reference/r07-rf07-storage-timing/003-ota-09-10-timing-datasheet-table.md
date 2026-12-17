---
category: reference
description: 看门狗复位与 OTA 时序的时序与数据手册参数表：面向 RF-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-07-014）。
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
- topic/ota
- ota
- platform/bench
- new
title: 看门狗复位与 OTA 时序：时序与数据手册参数表（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 看门狗复位与 OTA 时序：时序与数据手册参数表（验收）

> 实测导向（R07-RF-07-014）：看门狗复位与 OTA 时序 的 时序与数据手册参数表 采用 datasheet 口径，数值条件为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，禁止把计算值当实测。

R07-RF-07-014 索引：timing-datasheet-table；时序与数据手册参数表；验收；看门狗复位与 OTA 时序；tb_current_range；tb_timebase；capture_power_loss；measure_spi_timing；CH3/MISO；ext_trig；probe_ground_loop；181aba1ab924；校验 807b79e8304d103e790b76a6；指纹 9a483cb43ce47e7eb3838f23。 0x807b79e8304d103e790b76a6 0x9a483cb43ce47e7eb3838f23 0x181aba1ab924 0x807b79e8304d181aba。

## 知识点 1：看门狗复位与 OTA 时序 · 时序与数据手册参数表：验收结论与边界（R07-RF-07-014）

R07-RF-07-014 把 看门狗复位与 OTA 时序 的 时序与数据手册参数表 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。R07-RF-07-014 提醒 看门狗复位与 OTA 时序 的 时序与数据手册参数表 先确认 tb_timebase 状态字与 CH3/MISO 复用，再谈 capture_power_loss 的页边界与超时参数。

- 记录号：R07-RF-07-014；对象：看门狗复位与 OTA 时序（RF-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：IWDG 超时 4 s，OTA 下载 30 s 期间喂狗，安装 200 ms 暂停喂狗前完成，启动确认 30 s 内写标志。
- 目标模式：验收；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_current_range 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-RF-07-014）。

- R07-RF-07-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗复位与 OTA 时序（RF-07）：IWDG 超时 4 s，OTA 下载 30 s 期间喂狗，安装 200 ms 暂停喂狗前完成，启动确认 30 s 内写标志 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.009766 MB/s 约 30 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | tb_current_range 与 tb_timebase；接口调用 capture_power_loss / measure_spi_timing |
| F4 引脚/通道 | CH3/MISO；中断/事件 ext_trig |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 镜像 300 KB÷0.009766 MB/s≈30 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-RF-07-014 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：时序与数据手册参数表实操：看门狗复位与 OTA 时序接线与初始化（R07-RF-07-014）

R07-RF-07-014 面向 看门狗复位与 OTA 时序 的 时序与数据手册参数表，检查 CH3/MISO 复用与 3.3 V 供电后接入介质，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。R07-RF-07-014 面向 看门狗复位与 OTA 时序 的 时序与数据手册参数表，先执行 capture_power_loss 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-07-014）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-RF-07-014 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_timebase，调用 capture_power_loss 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 measure_spi_timing 输出，按 R07-RF-07-014 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 probe_ground_loop 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-RF-07-014）。

- 主代码示例（R07-RF-07-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-07-014 | 看门狗复位与 OTA 时序 | 时序与数据手册参数表 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_timebase pin=CH3/MISO irq=ext_trig；capture_power_loss / measure_spi_timing
echo "case=R07-RF-07-014 bench topic=ota cap_kb=300 page_b=4096 block_b=4096"
python3 - <<'PY'
print("R07-RF-07-014", "pin", "CH3/MISO", "metric", "300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-RF-07-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-07-014 台架/跟踪检查：看门狗复位与 OTA 时序 / 时序与数据手册参数表
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；tb_current_range 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_timebase 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.009766 MB/s 约 30 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-RF-07-014 batch=RF-07 topic=ota pin=CH3/MISO irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-RF-07-014：看门狗复位与 OTA 时序 在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 probe_ground_loop；日志对齐定位到 tb_timebase 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：异常定位：看门狗复位与 OTA 时序的probe_ground_loop（R07-RF-07-014）

若 看门狗复位与 OTA 时序 的 时序与数据手册参数表 只在高负载失败，R07-RF-07-014 对比空载与满载下的 tb_current_range 读回、300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志差异。R07-RF-07-014 针对 看门狗复位与 OTA 时序 的 时序与数据手册参数表，先量 3.3 V 供电、共地与 CH3/MISO 电平，将结论补进本页故障树。

- R07-RF-07-014 的故障与错误索引：

| 症状/错误线索（R07-RF-07-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_timebase，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH3/MISO 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-07-014 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-07-014）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 4：看门狗复位与 OTA 时序放行清单与维护要点（R07-RF-07-014）

对 看门狗复位与 OTA 时序 的 时序与数据手册参数表 做复盘，R07-RF-07-014 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。按 R07-RF-07-014 的记录，看门狗复位与 OTA 时序 的 时序与数据手册参数表，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-RF-07-014 交付前逐项勾选：
- [ ] 确认 看门狗复位与 OTA 时序 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-RF-07-014 已归档。
- [ ] 核对 R07-RF-07-014 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_timebase，确认 capture_power_loss 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-07-014 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-RF-07-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-07-014 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-07-014）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 看门狗复位与 OTA 时序 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：时序与数据手册参数表背后的tb_current_range与300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-RF-07-014）

看门狗复位与 OTA 时序 的 时序与数据手册参数表 在 R07-RF-07-014 里，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，与下方平台参数速查表交叉核对。按 R07-RF-07-014 的记录，看门狗复位与 OTA 时序 的 时序与数据手册参数表，从 tb_current_range 与 tb_timebase 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-RF-07-014）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-RF-07-014）：看门狗复位与 OTA 时序 须同时核对 CH3/MISO、tb_current_range 与 tb_timebase 的读回条件。
- 公式展开（R07-RF-07-014）：镜像 300 KB÷0.009766 MB/s≈30 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-RF-07-014 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-07-014 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-07-014） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.009766 MB/s 约 30 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 看门狗复位与 OTA 时序 数据手册为准 |

- R07-RF-07-014 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-RF-07-014） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.009766 MB/s 约 30 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 6：台架复核：看门狗复位与 OTA 时序的时序与数据手册参数表（R07-RF-07-014）

对 看门狗复位与 OTA 时序 的 时序与数据手册参数表 做 A/B 对照，R07-RF-07-014 保持 CH3/MISO 与负载不变，只切换 tb_current_range 配置并比较 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。就 看门狗复位与 OTA 时序 的 时序与数据手册参数表 而言，R07-RF-07-014，对 看门狗复位与 OTA 时序 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-RF-07-014 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-RF-07-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.009766 MB/s 约 30.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | probe_ground_loop | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-RF-07-014 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_timebase。

## 知识点 7：时序与数据手册参数表选型：看门狗复位与 OTA 时序的替代与边界（R07-RF-07-014）

R07-RF-07-014 面向 看门狗复位与 OTA 时序 的 时序与数据手册参数表，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。就 看门狗复位与 OTA 时序 的 时序与数据手册参数表 而言，R07-RF-07-014，评估 验收 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-RF-07-014 的跨平台与替代方案对照：

| 对照维度（R07-RF-07-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、ext_trig 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-07-014 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 capture_power_loss 与 probe_ground_loop。

- 兼容提醒（R07-RF-07-014）：核对 CH3/MISO 复用、tb_current_range/tb_timebase 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-07-014）

> 以下链接把 R07-RF-07-014 中的 看门狗复位与 OTA 时序 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 开发板掉电与 rootfs 只读：存储测试点与仪器探头（量产）](/docs/hardware/r07-hw05-powerloss-hardware/056-filesystem-13-16-storage-testpoint-probe)（硬件开发 · HW-05）
- [二进制结构体序列化落盘：CRC/ECC/校验和与数据恢复（排错）](/docs/software/r07-sw01-file-storage-programming/189-filesystem-05-10-crc-ecc-recovery)（软件编程 · SW-01）
- [深化：l7 工程 OTA 专题：学习计划与复盘（对照）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-083)（课程路线 · CR-01）
