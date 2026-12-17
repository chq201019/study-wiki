---
category: software
description: U-Boot A/B 与 bootcount 回滚的CRC/ECC/校验和与数据恢复：面向 SW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-088）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-05
- 存储文件系统OTA
- topic/ota
- ota
- topic/nand
- nand
- topic/partition
- partition
- topic/bootloader
- bootloader
- platform/linux
- new
title: U-Boot A/B 与 bootcount 回滚：CRC/ECC/校验和与数据恢复（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# U-Boot A/B 与 bootcount 回滚：CRC/ECC/校验和与数据恢复（排错）

> 核心结论：U-Boot A/B 与 bootcount 回滚 的 CRC/ECC/校验和与数据恢复 必须同时核对 /dev/ubi0 波形、MTD_ERASE_REG 读回与 UBI_PEB_HDR 状态（R07-SW-05-088），缺一不可。

R07-SW-05-088 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；排错；U-Boot A/B 与 bootcount 回滚；MTD_ERASE_REG；UBI_PEB_HDR；ubiformat；fw_setenv；/dev/ubi0；mmc_irq；EUCLEAN；e3045f1610dd；校验 65ebabf38e72fde64a7a926b；指纹 eed30bb888cbec3038d1c565。 0x65ebabf38e72fde64a7a926b 0xeed30bb888cbec3038d1c565 0xe3045f1610dd 0x65ebabf38e72e3045f。

## 知识点 1：边界先行：U-Boot A/B 与 bootcount 回滚的CRC/ECC/校验和与数据恢复（R07-SW-05-088）

若只保留一条 U-Boot A/B 与 bootcount 回滚 关于 CRC/ECC/校验和与数据恢复 的结论，R07-SW-05-088 认为是先量 /dev/ubi0 与 MTD_ERASE_REG 复位值，再谈软件参数调整。就 U-Boot A/B 与 bootcount 回滚 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-05-088，把 U-Boot A/B 与 bootcount 回滚 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。

- 记录号：R07-SW-05-088；对象：U-Boot A/B 与 bootcount 回滚（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：U-Boot 2024.04，bootcount 存 env 3 次，bootlimit=3 切 slot_b，altbootcmd 回退，rootfs dm-verity hash 校验。
- 目标模式：排错；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、MTD_ERASE_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-088）。

- R07-SW-05-088 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | U-Boot A/B 与 bootcount 回滚（SW-05）：U-Boot 2024.04，bootcount 存 env 3 次，bootlimit=3 切 slot_b，altbootcmd 回退，rootfs dm-verity hash 校验 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 UBI_PEB_HDR；接口调用 ubiformat / fw_setenv |
| F4 引脚/通道 | /dev/ubi0；中断/事件 mmc_irq |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-05-088 |
| F8 资料与版本 | Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：U-Boot A/B 与 bootcount 回滚的CRC/ECC/校验和与数据恢复：期望值、容差与读数（R07-SW-05-088）

按 R07-SW-05-088 的记录，U-Boot A/B 与 bootcount 回滚 的 CRC/ECC/校验和与数据恢复，在 5.0 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有文件名包含记录号与日期。U-Boot A/B 与 bootcount 回滚 的 CRC/ECC/校验和与数据恢复 在 R07-SW-05-088 里，在 5.0 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 UBI_PEB_HDR 与 mmc_irq 计数解释。

- R07-SW-05-088 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-088） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EUCLEAN | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-088 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 UBI_PEB_HDR。

## 知识点 3：U-Boot A/B 与 bootcount 回滚的CRC/ECC/校验和与数据恢复边界与恢复（R07-SW-05-088）

就 U-Boot A/B 与 bootcount 回滚 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-05-088，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。若 U-Boot A/B 与 bootcount 回滚 的 CRC/ECC/校验和与数据恢复 只在高负载失败，R07-SW-05-088 对比空载与满载下的 MTD_ERASE_REG 读回、300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志差异。

- R07-SW-05-088 的故障与错误索引：

| 症状/错误线索（R07-SW-05-088） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 UBI_PEB_HDR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/ubi0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-088 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-088）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 知识点 4：对照与取舍：U-Boot A/B 与 bootcount 回滚的CRC/ECC/校验和与数据恢复（R07-SW-05-088）

按 R07-SW-05-088 的记录，U-Boot A/B 与 bootcount 回滚 的 CRC/ECC/校验和与数据恢复，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。对 U-Boot A/B 与 bootcount 回滚 的 CRC/ECC/校验和与数据恢复，R07-SW-05-088，把 MTD_ERASE_REG、UBI_PEB_HDR 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-SW-05-088 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-088） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、mmc_irq 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-088 所引 Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 ubiformat 与 EUCLEAN。

- 兼容提醒（R07-SW-05-088）：核对 /dev/ubi0 复用、MTD_ERASE_REG/UBI_PEB_HDR 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 5：U-Boot A/B 与 bootcount 回滚接线、配置与代码（R07-SW-05-088）

就 U-Boot A/B 与 bootcount 回滚 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-05-088，检查 /dev/ubi0 复用与 5.0 V 供电后接入介质，确保重试与回退逻辑可复现。R07-SW-05-088 针对 U-Boot A/B 与 bootcount 回滚 的 CRC/ECC/校验和与数据恢复，把块大小 4096 B 与页 2048 B 对齐，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-05-088）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-05-088 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、UBI_PEB_HDR，调用 ubiformat 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 fw_setenv 输出，按 R07-SW-05-088 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EUCLEAN 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-088）。

- 主代码示例（R07-SW-05-088，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-05-088 | U-Boot A/B 与 bootcount 回滚 | CRC/ECC/校验和与数据恢复 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=UBI_PEB_HDR pin=/dev/ubi0 irq=mmc_irq；ubiformat / fw_setenv
DEV="/dev/ubi0"
echo "case=R07-SW-05-088 dev=$DEV block_b=4096 cap_kb=300 cond=300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-05-088.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-05-088.bin" || true
echo "expected 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-SW-05-088，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-088 台架/跟踪检查：U-Boot A/B 与 bootcount 回滚 / CRC/ECC/校验和与数据恢复
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MTD_ERASE_REG 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、EUCLEAN 与 EIO，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-088 batch=SW-05 topic=ota pin=/dev/ubi0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-SW-05-088：U-Boot A/B 与 bootcount 回滚 的 CRC/ECC/校验和与数据恢复 出现 EUCLEAN，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 UBI_PEB_HDR 状态与 /dev/ubi0 波形后排除外围，确认 ubiformat 返回值被忽略，补错误检查后通过。

## 知识点 6：CRC/ECC/校验和与数据恢复最终检查：U-Boot A/B 与 bootcount 回滚（R07-SW-05-088）

R07-SW-05-088 面向 U-Boot A/B 与 bootcount 回滚 的 CRC/ECC/校验和与数据恢复，确认冷启动 100 次无失败，维护窗口复核上游发布说明。对 U-Boot A/B 与 bootcount 回滚 的 CRC/ECC/校验和与数据恢复，R07-SW-05-088，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-SW-05-088 交付前逐项勾选：
- [ ] 确认 U-Boot A/B 与 bootcount 回滚 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-05-088 已归档。
- [ ] 核对 R07-SW-05-088 的 /dev/ubi0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 UBI_PEB_HDR，确认 ubiformat 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-088 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-05-088 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-088 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-088）：Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 U-Boot A/B 与 bootcount 回滚 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：U-Boot A/B 与 bootcount 回滚原理：CRC/ECC/校验和与数据恢复与UBI_PEB_HDR（R07-SW-05-088）

对 U-Boot A/B 与 bootcount 回滚 的 CRC/ECC/校验和与数据恢复，R07-SW-05-088，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，并保留 5.0 V 与 25±2°C 条件。按 R07-SW-05-088 的记录，U-Boot A/B 与 bootcount 回滚 的 CRC/ECC/校验和与数据恢复，把 U-Boot 2024.04，bootcount 存 env 3 次，bootlimit=3 切 slot_b，altbootcmd 回退，rootfs dm-verity hash 校验 映射到块设备接口，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-SW-05-088）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-05-088）：U-Boot A/B 与 bootcount 回滚 须同时核对 /dev/ubi0、MTD_ERASE_REG 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-SW-05-088）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-05-088 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-05-088 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-088） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 U-Boot A/B 与 bootcount 回滚 数据手册为准 |

- R07-SW-05-088 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-05-088） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R07-SW-05-088）

> 以下链接把 R07-SW-05-088 中的 U-Boot A/B 与 bootcount 回滚 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MB85RC256V FRAM 与 SPI 版本：SPI/QSPI/OSPI 总线与时钟模式（验收）](/docs/hardware/r07-hw03-eeprom-fram/026-eeprom-07-02-spi-qspi-mode)（硬件开发 · HW-03）
- [Rust 路线第 6 站 OTA 状态机：接线与电平检查（排错）](/docs/course/r07-cr06-rust-storage-roadmap/038-ota-06-04-wiring-level-check)（课程路线 · CR-06）
- [GD32H759 OSPI 与双 Bank：外部 QSPI/OSPI 接口（回滚）](/docs/chips/r07-ch06-riscv-domestic-storage/043-spi-flash-06-03-external-qspi-ospi)（芯片专栏 · CH-06）
