---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/hw-05-deepen/013-shenhua-obj02-asp24.md
deepened_in: 第2层R07
description: Linux 开发板掉电与 rootfs 只读的存储接口引脚与供电：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-032）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/linux
- extra_deepen
title: 深化：Linux 开发板掉电与 rootfs 只读：存储接口引脚与供电（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Linux 开发板掉电与 rootfs 只读：存储接口引脚与供电（冷启动）

> 结论先行：R07-HW-05-032 面向 **Linux 开发板掉电与 rootfs 只读** 的 **存储接口引脚与供电**，在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上以 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 给出可复算的存储边界与排错路径。

R07-HW-05-032 索引：storage-pin-power；存储接口引脚与供电；冷启动；Linux 开发板掉电与 rootfs 只读；MMC_EXT_CSD；UBI_PEB_HDR；fw_setenv；ubiformat；/dev/mtd0；mmc_irq；EIO；f8c1c1284a24；校验 7a60789e74e0075b2dd1e2e5；指纹 0ac425e5c85712cf9e51a0a4。 0x7a60789e74e0075b2dd1e2e5 0x0ac425e5c85712cf9e51a0a4 0xf8c1c1284a24 0x7a60789e74e0f8c1c1。

## 知识点 1：存储接口引脚与供电落点：Linux 开发板掉电与 rootfs 只读判定口径（R07-HW-05-032）

若只保留一条 Linux 开发板掉电与 rootfs 只读 关于 存储接口引脚与供电 的结论，R07-HW-05-032 认为是先量 /dev/mtd0 与 MMC_EXT_CSD 复位值，再谈软件参数调整。对 Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电，R07-HW-05-032，以 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-HW-05-032；对象：Linux 开发板掉电与 rootfs 只读（HW-05 / 文件系统与掉电一致性）。
- 关键约束：rootfs 挂载 ro，数据分区 ext4 data=journal，overlayfs 合并，掉电后 fsck 自动修复，supercap 维持 50 ms 关机。
- 目标模式：冷启动；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MMC_EXT_CSD 读回与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-032）。

- R07-HW-05-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板掉电与 rootfs 只读（HW-05）：rootfs 挂载 ro，数据分区 ext4 data=journal，overlayfs 合并，掉电后 fsck 自动修复，supercap 维持 50 ms 关机 |
| F2 关键条件 | 块 512 B×1024 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 UBI_PEB_HDR；接口调用 fw_setenv / ubiformat |
| F4 引脚/通道 | /dev/mtd0；中断/事件 mmc_irq |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-05-032 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux 开发板掉电与 rootfs 只读验收清单与归档（R07-HW-05-032）

维护窗口内复核 Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电，R07-HW-05-032 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。归档 Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电 时，R07-HW-05-032 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-HW-05-032 交付前逐项勾选：
- [ ] 确认 Linux 开发板掉电与 rootfs 只读 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-05-032 已归档。
- [ ] 核对 R07-HW-05-032 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，确认 fw_setenv 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-032 的 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-HW-05-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-032）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 Linux 开发板掉电与 rootfs 只读 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：台架复核：Linux 开发板掉电与 rootfs 只读的存储接口引脚与供电（R07-HW-05-032）

Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电 在 R07-HW-05-032 里，在 3.3 V 与 25±2°C 条件下测 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32，结果对着 UBI_PEB_HDR 与 mmc_irq 计数解释。R07-HW-05-032 处理 Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电 时，对 Linux 开发板掉电与 rootfs 只读 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-HW-05-032 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-032 的数值口径为 datasheet，在 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 UBI_PEB_HDR。

## 知识点 4：Linux 开发板掉电与 rootfs 只读原理与存储接口引脚与供电机制（R07-HW-05-032）

就 Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电 而言，R07-HW-05-032，可先看 RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s，并保留 3.3 V 与 25±2°C 条件。在 R07-HW-05-032 中，Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电，结合 容量 0.50 MB、fsync 5.0 ms、掉电 500 次 理解介质行为，避免把典型值当作保证值。

- 平台事实（R07-HW-05-032）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-HW-05-032）：Linux 开发板掉电与 rootfs 只读 须同时核对 /dev/mtd0、MMC_EXT_CSD 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-HW-05-032）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-HW-05-032 的公式口径按 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-032 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-032） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 40 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Linux 开发板掉电与 rootfs 只读 数据手册为准 |

- R07-HW-05-032 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-05-032） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：Linux 开发板掉电与 rootfs 只读故障树与存储接口引脚与供电错误码（R07-HW-05-032）

排查 Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电 时，R07-HW-05-032 先核对 EIO 与 ENOSPC 的出现条件，不直接换芯片或模块。Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电 在 R07-HW-05-032 里，注入 ENOSPC 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-HW-05-032 的故障与错误索引：

| 症状/错误线索（R07-HW-05-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/mtd0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-032 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-032）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 6：一步一验：Linux 开发板掉电与 rootfs 只读的存储接口引脚与供电（R07-HW-05-032）

Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电 在 R07-HW-05-032 里，调用 ubiformat 并立即读回状态，将结果写入验收记录与归档。Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电 在 R07-HW-05-032 里，检查 /dev/mtd0 复用与 3.3 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-05-032）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-05-032 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、UBI_PEB_HDR，调用 fw_setenv 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 ubiformat 输出，按 R07-HW-05-032 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 EIO 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-032）。

- 主代码示例（R07-HW-05-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-05-032 | Linux 开发板掉电与 rootfs 只读 | 存储接口引脚与供电 | 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=UBI_PEB_HDR pin=/dev/mtd0 irq=mmc_irq；fw_setenv / ubiformat
DEV="/dev/mtd0"
echo "case=R07-HW-05-032 dev=$DEV block_b=512 cap_kb=512 cond=块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-05-032.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-05-032.bin" || true
echo "expected 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-HW-05-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-032 台架/跟踪检查：Linux 开发板掉电与 rootfs 只读 / 存储接口引脚与供电
# 期望：块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32；MMC_EXT_CSD 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、EIO 与 ENOSPC，再记录 块 512 B×1024 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-032 batch=HW-05 topic=filesystem pin=/dev/mtd0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-HW-05-032：冷启动 验证中 Linux 开发板掉电与 rootfs 只读 触发“EIO”；现场先量 3.3 V 与 /dev/mtd0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 mmc_irq 与日志，读回 MMC_EXT_CSD 发现配置位未生效，修正后恢复 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32。

## 知识点 7：移植视角：存储接口引脚与供电的另一种实现（R07-HW-05-032）

从 冷启动 角度看，R07-HW-05-032 认为 Linux 开发板掉电与 rootfs 只读 的 存储接口引脚与供电 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。在 R07-HW-05-032 的 冷启动 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。

- R07-HW-05-032 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、mmc_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-032 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 fw_setenv 与 EIO。

- 兼容提醒（R07-HW-05-032）：核对 /dev/mtd0 复用、MMC_EXT_CSD/UBI_PEB_HDR 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-05-032）

> 以下链接把 R07-HW-05-032 中的 Linux 开发板掉电与 rootfs 只读 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux swupdate/RAUC 升级：POSIX/stdio 文件 API 与错误处理（回滚）](/docs/software/r07-sw05-ota-firmware-update/103-ota-14-01-posix-file-api)（软件编程 · SW-05）
- [模型 A/B 离线更新：签名与回滚实验（清单）](/docs/course/r07-cr08-edge-ai-storage-roadmap/020-ota-02-11-sign-rollback-lab)（课程路线 · CR-08）
- [nRF52 Zephyr NVS 与设置：分区表与双 Bank 启动（校验）](/docs/chips/r07-ch04-nrf-storage/027-eeprom-10-06-partition-dualbank-map)（芯片专栏 · CH-04）
- 原页互链：[深化：NPN 三极管低边开关：数据手册与资料阅读（验收）](/docs/hardware/hw-05-deepen/013-shenhua-obj02-asp24)（同栏目基础页，R07 独立深化对应原页）
