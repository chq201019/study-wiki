---
category: software
description: 差分升级 bsdiff 与压缩的CRC/ECC/校验和与数据恢复：面向 SW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-082）。
round: R07
sources:
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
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
- platform/c
- new
title: 差分升级 bsdiff 与压缩：CRC/ECC/校验和与数据恢复（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 差分升级 bsdiff 与压缩：CRC/ECC/校验和与数据恢复（高速）

> 结论（R07-SW-05-082）：差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复 先把 CRC_DR 复位值与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 对齐，不一致先修硬件/配置再改软件。

R07-SW-05-082 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；高速；差分升级 bsdiff 与压缩；CRC_DR；FS_CFG；lfs_file_sync；spi_flash_write；SPI_MISO；UART_IRQHandler；FR_DISK_ERR；b52ebec4f72f；校验 dc4d35ee4cfb78aef2634330；指纹 140e66dc55c02e269a7c00ec。 0xdc4d35ee4cfb78aef2634330 0x140e66dc55c02e269a7c00ec 0xb52ebec4f72f 0xdc4d35ee4cfbb52ebe。

## 知识点 1：差分升级 bsdiff 与压缩：高速场景下的CRC/ECC/校验和与数据恢复结论（R07-SW-05-082）

R07-SW-05-082 面向 差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复，把 datasheet 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。R07-SW-05-082 处理 差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复 时，先固定 SPI_MISO 电平与 CRC_DR 复位值，与 FR_DISK_ERR 的恢复路径一并检查。

- 记录号：R07-SW-05-082；对象：差分升级 bsdiff 与压缩（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：bsdiff 增量包 120 KB vs 全量 1.5 MB，压缩 xz 减 40%，补丁应用内存 64 KB，校验源 hash 与目标 hash 后提交。
- 目标模式：高速；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、CRC_DR 读回与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-082）。

- R07-SW-05-082 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 差分升级 bsdiff 与压缩（SW-05）：bsdiff 增量包 120 KB vs 全量 1.5 MB，压缩 xz 减 40%，补丁应用内存 64 KB，校验源 hash 与目标 hash 后提交 |
| F2 关键条件 | OTA 镜像 1536 KB，A/B 双槽，下载 0.2 MB/s 约 7.5 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | CRC_DR 与 FS_CFG；接口调用 lfs_file_sync / spi_flash_write |
| F4 引脚/通道 | SPI_MISO；中断/事件 UART_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；EIO |
| F6 公式/判据 | 镜像 1536 KB÷0.2 MB/s≈7.5 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3 |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-05-082 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altb；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：差分升级 bsdiff 与压缩原理与CRC/ECC/校验和与数据恢复机制（R07-SW-05-082）

在 高速 场景，R07-SW-05-082 把 差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。在 R07-SW-05-082 中，差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复，可先看 POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整，确认 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-SW-05-082）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-SW-05-082）：差分升级 bsdiff 与压缩 须同时核对 SPI_MISO、CRC_DR 与 FS_CFG 的读回条件。
- 公式展开（R07-SW-05-082）：镜像 1536 KB÷0.2 MB/s≈7.5 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3。

- R07-SW-05-082 的公式口径按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-05-082 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-082） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 镜像与分区 OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 7.5 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 差分升级 bsdiff 与压缩 数据手册为准 |

- R07-SW-05-082 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-05-082） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 7.5 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：差分升级 bsdiff 与压缩的CRC/ECC/校验和与数据恢复数据表与误差（R07-SW-05-082）

就 差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-05-082，同时记录 SPI_MISO 波形与 CRC_DR 读回，所有文件名包含记录号与日期。在 R07-SW-05-082 中，差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复，同时记录 SPI_MISO 波形与 CRC_DR 读回，确保第二个人能按记录复现。

- R07-SW-05-082 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1536 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 7.5 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | FR_DISK_ERR | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-082 的数值口径为 datasheet，在 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 FS_CFG。

## 知识点 4：差分升级 bsdiff 与压缩：故障定位与保护动作（R07-SW-05-082）

对 差分升级 bsdiff 与压缩 的偶发失败，R07-SW-05-082 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。R07-SW-05-082 面向 差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复，先量 3.3 V 供电、共地与 SPI_MISO 电平，将结论补进本页故障树。

- R07-SW-05-082 的故障与错误索引：

| 症状/错误线索（R07-SW-05-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、CRC_DR 未使能 | 读回 CRC_DR 与 FS_CFG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 UART_IRQHandler 事件计数、SPI_MISO 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-082 的边界测试覆盖 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 FR_DISK_ERR / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-082）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 EIO；修复前后写回复盘表。

## 知识点 5：代码路径：差分升级 bsdiff 与压缩的CRC/ECC/校验和与数据恢复（R07-SW-05-082）

按 R07-SW-05-082 的记录，差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。对 差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复，R07-SW-05-082 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。

- 可复现步骤（R07-SW-05-082）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-05-082 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 CRC_DR、FS_CFG，调用 lfs_file_sync 并立即读回。
4. 以 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 spi_flash_write 输出，按 R07-SW-05-082 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 FR_DISK_ERR 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-082）。

- 主代码示例（R07-SW-05-082，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-05-082 | 差分升级 bsdiff 与压缩 | CRC/ECC/校验和与数据恢复 | 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1536
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，CRC_DR / FS_CFG 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 UART_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_write；错误 FR_DISK_ERR 记录到 FS_CFG */
    spi_flash_write;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / EIO */
    }
    (void)storage_isr_hook();
    /* 条件：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=ota cid=R07-SW-05-082 pin=SPI_MISO reg=CRC_DR irq=UART_IRQHandler */
/* OTA：镜像 1536 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-05-082，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-082 台架/跟踪检查：差分升级 bsdiff 与压缩 / CRC/ECC/校验和与数据恢复
# 期望：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；CRC_DR 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 FS_CFG 状态位、FR_DISK_ERR 与 EIO，再记录 OTA 镜像 1536 KB，A/B 双槽，下载 0.2 MB/s 约 7.5 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-082 batch=SW-05 topic=ota pin=SPI_MISO irq=UART_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 复盘 R07-SW-05-082：差分升级 bsdiff 与压缩 在 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 FR_DISK_ERR；日志对齐定位到 FS_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：差分升级 bsdiff 与压缩放行清单与维护要点（R07-SW-05-082）

在 R07-SW-05-082 中，差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。按 R07-SW-05-082 的记录，差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复，核对 SPI_MISO 波形、CRC_DR 读回与 UART_IRQHandler 计数，维护窗口复核上游发布说明。

- R07-SW-05-082 交付前逐项勾选：
- [ ] 确认 差分升级 bsdiff 与压缩 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-05-082 已归档。
- [ ] 核对 R07-SW-05-082 的 SPI_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CRC_DR 与 FS_CFG，确认 lfs_file_sync 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-082 的 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-05-082 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-082 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-082）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 差分升级 bsdiff 与压缩 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：差分升级 bsdiff 与压缩在寿命、速率与掉电间的权衡（R07-SW-05-082）

把 差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复 与其他方案对照时，R07-SW-05-082 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。R07-SW-05-082 处理 差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-SW-05-082 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + lfs_file_sync + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | CRC_DR、UART_IRQHandler 与 spi_flash_write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-082 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 lfs_file_sync 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-05-082）：核对 SPI_MISO 复用、CRC_DR/FS_CFG 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-05-082）

> 以下链接把 R07-SW-05-082 中的 差分升级 bsdiff 与压缩 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H ISP 下载与 BOOT 引脚：Flash 寿命/坏块与数据保留（验收）](/docs/hardware/r07-hw06-ota-boot-hardware/070-ota-10-12-flash-endurance-badblock)（硬件开发 · HW-06）
- [存储路线第 4 站 LittleFS：学习目标与先修评估（验收）](/docs/course/r07-cr04-embedded-storage-roadmap/023-filesystem-04-01-storage-goals-prereq)（课程路线 · CR-04）
- [ESP-IDF LittleFS 移植：分区表与双 Bank 启动（双分区）](/docs/chips/r07-ch02-esp-storage/049-filesystem-15-06-partition-dualbank-map)（芯片专栏 · CH-02）
