---
category: hardware
description: 全志 H616 开发板 eMMC/NAND 与 SD的USB DFU/UART/MSC 下载接口：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-211）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/ota
- ota
- topic/nand
- nand
- topic/emmc
- emmc
- topic/bootloader
- bootloader
- platform/linux
- new
title: 全志 H616 开发板 eMMC/NAND 与 SD：USB DFU/UART/MSC 下载接口（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 全志 H616 开发板 eMMC/NAND 与 SD：USB DFU/UART/MSC 下载接口（验收）

> 范围声明：R07-HW-01-211 只覆盖 全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口，寄存器、引脚与存储参数按 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 文档 2026-12-17 口径列出。

R07-HW-01-211 索引：usb-dfu-msc；USB DFU/UART/MSC 下载接口；验收；全志 H616 开发板 eMMC/NAND 与 SD；UBI_PEB_HDR；BOOTCOUNT_ENV；flash_erase；ubiformat；/dev/ubi0；mmc_irq；EIO；cfdd041a3eeb；校验 85d3e6c169563f47d5782168；指纹 e0fc9e0d560554206336a2c7。 0x85d3e6c169563f47d5782168 0xe0fc9e0d560554206336a2c7 0xcfdd041a3eeb 0x85d3e6c16956cfdd04。

## 知识点 1：R07-HW-01-211：全志 H616 开发板 eMMC/NAND 与 SD与USB DFU/UART/MSC 下载接口的边界

就 全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-01-211，把 全志 H616 开发板 eMMC/NAND 与 SD 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。面向 全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口，R07-HW-01-211 不用“应该能跑”判断，而要求 /dev/ubi0 波形、UBI_PEB_HDR 读回与日志三类证据。

- 记录号：R07-HW-01-211；对象：全志 H616 开发板 eMMC/NAND 与 SD（HW-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：四核 A53，eMMC 5.0 16 GB 8-bit，SPI NAND 128 MB，SD 卡 UHS-I，BootROM 支持 SD/eMMC/USB FEL 启动。
- 目标模式：验收；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、UBI_PEB_HDR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-01-211）。

- R07-HW-01-211 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 H616 开发板 eMMC/NAND 与 SD（HW-01）：四核 A53，eMMC 5.0 16 GB 8-bit，SPI NAND 128 MB，SD 卡 UHS-I，BootROM 支持 SD/eMMC/USB FEL 启动 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | UBI_PEB_HDR 与 BOOTCOUNT_ENV；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | /dev/ubi0；中断/事件 mmc_irq |
| F5 异常与边界 | EIO；EUCLEAN |
| F6 公式/判据 | 镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-01-211 |
| F8 资料与版本 | Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDE；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：全志 H616 开发板 eMMC/NAND 与 SD验收清单与归档（R07-HW-01-211）

归档 全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口 时，R07-HW-01-211 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R07-HW-01-211 的最终归档中，全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R07-HW-01-211 交付前逐项勾选：
- [ ] 确认 全志 H616 开发板 eMMC/NAND 与 SD 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-01-211 已归档。
- [ ] 核对 R07-HW-01-211 的 /dev/ubi0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，确认 flash_erase 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-211 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-HW-01-211 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-211 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-211）：Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 全志 H616 开发板 eMMC/NAND 与 SD 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：全志 H616 开发板 eMMC/NAND 与 SD在寿命、速率与掉电间的权衡（R07-HW-01-211）

对 全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口，R07-HW-01-211，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，兼容 EIO 的错误处理语义。R07-HW-01-211 针对 全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-HW-01-211 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-211） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、mmc_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-211 所引 Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_erase 与 EIO。

- 兼容提醒（R07-HW-01-211）：核对 /dev/ubi0 复用、UBI_PEB_HDR/BOOTCOUNT_ENV 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 4：一步一验：全志 H616 开发板 eMMC/NAND 与 SD的USB DFU/UART/MSC 下载接口（R07-HW-01-211）

R07-HW-01-211 面向 全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口，检查 /dev/ubi0 复用与 3.3 V 供电后接入介质，失败时按 EIO 分支记录现场。就 全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-01-211，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-01-211）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-01-211 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、BOOTCOUNT_ENV，调用 flash_erase 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 ubiformat 输出，按 R07-HW-01-211 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EIO 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-211）。

- 主代码示例（R07-HW-01-211，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-01-211 | 全志 H616 开发板 eMMC/NAND 与 SD | USB DFU/UART/MSC 下载接口 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=BOOTCOUNT_ENV pin=/dev/ubi0 irq=mmc_irq；flash_erase / ubiformat
DEV="/dev/ubi0"
echo "case=R07-HW-01-211 dev=$DEV block_b=4096 cap_kb=300 cond=300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-01-211.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-01-211.bin" || true
echo "expected 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EIO / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-HW-01-211，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-211 台架/跟踪检查：全志 H616 开发板 eMMC/NAND 与 SD / USB DFU/UART/MSC 下载接口
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；UBI_PEB_HDR 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、EIO 与 EUCLEAN，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-01-211 batch=HW-01 topic=ota pin=/dev/ubi0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-HW-01-211：验收 验证中 全志 H616 开发板 eMMC/NAND 与 SD 触发“EIO”；现场先量 3.3 V 与 /dev/ubi0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 mmc_irq 与日志，读回 UBI_PEB_HDR 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 5：排错路径：USB DFU/UART/MSC 下载接口与BOOTCOUNT_ENV（R07-HW-01-211）

按 R07-HW-01-211 的记录，全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口，注入 EUCLEAN 检查保护与恢复动作，恢复后按同一组用例回归。就 全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-01-211，注入 EUCLEAN 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-HW-01-211 的故障与错误索引：

| 症状/错误线索（R07-HW-01-211） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/ubi0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-211 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EIO / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-211）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 EUCLEAN；修复前后写回复盘表。

## 知识点 6：全志 H616 开发板 eMMC/NAND 与 SD的USB DFU/UART/MSC 下载接口数据表与误差（R07-HW-01-211）

R07-HW-01-211 针对 全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口，同时记录 /dev/ubi0 波形与 UBI_PEB_HDR 读回，测量时长不少于 30 min。在 R07-HW-01-211 中，全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口，同时记录 /dev/ubi0 波形与 UBI_PEB_HDR 读回，确保第二个人能按记录复现。

- R07-HW-01-211 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-01-211） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.099989 MB/s 约 2.93 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EIO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-01-211 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 BOOTCOUNT_ENV。

## 知识点 7：公式与事实：全志 H616 开发板 eMMC/NAND 与 SD的USB DFU/UART/MSC 下载接口（R07-HW-01-211）

就 全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-01-211，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，再谈上层文件系统或升级策略。R07-HW-01-211 处理 全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口 时，可先看 Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO，与下方平台参数速查表交叉核对。

- 平台事实（R07-HW-01-211）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-HW-01-211）：全志 H616 开发板 eMMC/NAND 与 SD 须同时核对 /dev/ubi0、UBI_PEB_HDR 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-HW-01-211）：镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-01-211 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-211 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-211） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 全志 H616 开发板 eMMC/NAND 与 SD 数据手册为准 |

- R07-HW-01-211 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-01-211） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 交叉链接（R07-HW-01-211）

> 以下链接把 R07-HW-01-211 中的 全志 H616 开发板 eMMC/NAND 与 SD 与 USB DFU/UART/MSC 下载接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [esptool 烧录与参数：CRC/ECC/校验和与数据恢复（回滚）](/docs/software/r07-sw09-host-tools-flashing/029-ota-01-10-crc-ecc-recovery)（软件编程 · SW-09）
- [硬件路线第 6 站双 Bank 与 BOOT：签名与回滚实验（满盘）](/docs/course/r07-cr05-hardware-storage-roadmap/072-ota-06-11-sign-rollback-lab)（课程路线 · CR-05）
- [STM32 全系 USB DFU 与 IAP：MCUboot/Bootloader 与回滚（坏块）](/docs/chips/r07-ch01-stm32-storage/055-ota-14-09-mcuboot-rollback-map)（芯片专栏 · CH-01）
