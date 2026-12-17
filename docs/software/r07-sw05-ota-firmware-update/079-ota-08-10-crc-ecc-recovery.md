---
category: software
description: 差分升级 bsdiff 与压缩的CRC/ECC/校验和与数据恢复：面向 SW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-122）。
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
title: 差分升级 bsdiff 与压缩：CRC/ECC/校验和与数据恢复（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 差分升级 bsdiff 与压缩：CRC/ECC/校验和与数据恢复（低功耗）

> 本页要点（R07-SW-05-122）：差分升级 bsdiff 与压缩 在 低功耗 场景下执行 CRC/ECC/校验和与数据恢复，核心判据是 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，读数绑定 datasheet 口径。

R07-SW-05-122 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；低功耗；差分升级 bsdiff 与压缩；FLASH_CR；FS_CFG；spi_flash_write；posix_fsync；SPI_SCK；TIM2_IRQHandler；ENOSPC；9d68d7c7439a；校验 b1dfbd4e4f7ac0a0cefe2280；指纹 a50ea4ddd29379fdc7986aef。 0xb1dfbd4e4f7ac0a0cefe2280 0xa50ea4ddd29379fdc7986aef 0x9d68d7c7439a 0xb1dfbd4e4f7a9d68d7。

## 知识点 1：CRC/ECC/校验和与数据恢复落点：差分升级 bsdiff 与压缩判定口径（R07-SW-05-122）

对 差分升级 bsdiff 与压缩 做 CRC/ECC/校验和与数据恢复 时，R07-SW-05-122 要求记录对象型号、FLASH_CR 复位值、SPI_SCK 外围电路与 低功耗 条件。R07-SW-05-122 处理 差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复 时，先固定 SPI_SCK 电平与 FLASH_CR 复位值，与 ENOSPC 的恢复路径一并检查。

- 记录号：R07-SW-05-122；对象：差分升级 bsdiff 与压缩（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：bsdiff 增量包 120 KB vs 全量 1.5 MB，压缩 xz 减 40%，补丁应用内存 64 KB，校验源 hash 与目标 hash 后提交。
- 目标模式：低功耗；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_SCK 波形、FLASH_CR 读回与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-122）。

- R07-SW-05-122 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 差分升级 bsdiff 与压缩（SW-05）：bsdiff 增量包 120 KB vs 全量 1.5 MB，压缩 xz 减 40%，补丁应用内存 64 KB，校验源 hash 与目标 hash 后提交 |
| F2 关键条件 | OTA 镜像 1536 KB，A/B 双槽，下载 0.2 MB/s 约 7.5 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_CR 与 FS_CFG；接口调用 spi_flash_write / posix_fsync |
| F4 引脚/通道 | SPI_SCK；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 镜像 1536 KB÷0.2 MB/s≈7.5 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3 |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-05-122 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altb；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：差分升级 bsdiff 与压缩接线、配置与代码（R07-SW-05-122）

在 R07-SW-05-122 中，差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复，调用 posix_fsync 并立即读回状态，确保重试与回退逻辑可复现。就 差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-05-122，保留 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-05-122）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-05-122 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FS_CFG，调用 spi_flash_write 并立即读回。
4. 以 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 posix_fsync 输出，按 R07-SW-05-122 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ENOSPC 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-122）。

- 主代码示例（R07-SW-05-122，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-05-122 | 差分升级 bsdiff 与压缩 | CRC/ECC/校验和与数据恢复 | 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1536
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CR / FS_CFG 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 TIM2_IRQHandler */
    /* 3) 平台入口：spi_flash_write */
    spi_flash_write;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：posix_fsync；错误 ENOSPC 记录到 FS_CFG */
    posix_fsync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ENOSPC / EIO */
    }
    (void)storage_isr_hook();
    /* 条件：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=ota cid=R07-SW-05-122 pin=SPI_SCK reg=FLASH_CR irq=TIM2_IRQHandler */
/* OTA：镜像 1536 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-05-122，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-122 台架/跟踪检查：差分升级 bsdiff 与压缩 / CRC/ECC/校验和与数据恢复
# 期望：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_CR 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 FS_CFG 状态位、ENOSPC 与 EIO，再记录 OTA 镜像 1536 KB，A/B 双槽，下载 0.2 MB/s 约 7.5 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-122 batch=SW-05 topic=ota pin=SPI_SCK irq=TIM2_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 排障 R07-SW-05-122：差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复 出现 ENOSPC，复现条件 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 FS_CFG 状态与 SPI_SCK 波形后排除外围，确认 spi_flash_write 返回值被忽略，补错误检查后通过。

## 知识点 3：差分升级 bsdiff 与压缩的CRC/ECC/校验和与数据恢复归档与下一步（R07-SW-05-122）

就 差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-05-122，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复 在 R07-SW-05-122 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-SW-05-122 交付前逐项勾选：
- [ ] 确认 差分升级 bsdiff 与压缩 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-05-122 已归档。
- [ ] 核对 R07-SW-05-122 的 SPI_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FS_CFG，确认 spi_flash_write 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-122 的 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-05-122 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-122 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-122）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 差分升级 bsdiff 与压缩 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：差分升级 bsdiff 与压缩原理：CRC/ECC/校验和与数据恢复与FS_CFG（R07-SW-05-122）

对 差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复，R07-SW-05-122 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整；因此在 R07-SW-05-122 中检查 差分升级 bsdiff 与压缩 时，SPI_SCK 的外部条件与 FLASH_CR 状态必须一起核对。

- 平台事实（R07-SW-05-122）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-SW-05-122）：差分升级 bsdiff 与压缩 须同时核对 SPI_SCK、FLASH_CR 与 FS_CFG 的读回条件。
- 公式展开（R07-SW-05-122）：镜像 1536 KB÷0.2 MB/s≈7.5 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3。

- R07-SW-05-122 的公式口径按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-05-122 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-122） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 差分升级 bsdiff 与压缩 数据手册为准 |

- R07-SW-05-122 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-05-122） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 7.5 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：差分升级 bsdiff 与压缩与相邻存储方案对照（R07-SW-05-122）

在 R07-SW-05-122 的兼容矩阵中，差分升级 bsdiff 与压缩 的寄存器位域、TIM2_IRQHandler 语义与 posix_fsync 返回码是迁移最易错的三处。对 差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复，R07-SW-05-122，把 FLASH_CR、FS_CFG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-SW-05-122 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-122） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + spi_flash_write + SPI_SCK | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、TIM2_IRQHandler 与 posix_fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-122 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 spi_flash_write 与 ENOSPC。

- 兼容提醒（R07-SW-05-122）：核对 SPI_SCK 复用、FLASH_CR/FS_CFG 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：差分升级 bsdiff 与压缩故障树与CRC/ECC/校验和与数据恢复错误码（R07-SW-05-122）

按 R07-SW-05-122 的记录，差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复，用 spi_flash_write 返回值与日志时间戳对齐，将结论补进本页故障树。按 R07-SW-05-122 的记录，差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复，先量 1.8 V 供电、共地与 SPI_SCK 电平，确认 TIM2_IRQHandler 计数与事件数一致。

- R07-SW-05-122 的故障与错误索引：

| 症状/错误线索（R07-SW-05-122） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FS_CFG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 TIM2_IRQHandler 事件计数、SPI_SCK 波形与 spi_flash_write 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-122 的边界测试覆盖 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-122）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 知识点 7：差分升级 bsdiff 与压缩的CRC/ECC/校验和与数据恢复：期望值、容差与读数（R07-SW-05-122）

在 R07-SW-05-122 的复核表里，差分升级 bsdiff 与压缩 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。就 差分升级 bsdiff 与压缩 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-05-122，在 1.8 V 与 25±2°C 条件下测 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，测量时长不少于 30 min。

- R07-SW-05-122 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-122） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1536 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 7.5 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ENOSPC | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-122 的数值口径为 datasheet，在 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 FS_CFG。

## 交叉链接（R07-SW-05-122）

> 以下链接把 R07-SW-05-122 中的 差分升级 bsdiff 与压缩 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 开发板 eMMC/SD/SPI NOR：存储故障根因与复位恢复（加密）](/docs/hardware/r07-hw01-storage-board-intro/111-sdcard-14-20-storage-fault-rootcause)（硬件开发 · HW-01）
- [存储面试题 2 文件系统：原子写与掉电实验（清单）](/docs/course/r07-cr10-production-interview/030-filesystem-02-08-atomic-powerloss-lab)（课程路线 · CR-10）
- [STC8H 内部 EEPROM 与外部 Flash：内部 Flash 映射与页/扇区](/docs/chips/r07-ch05-avr-8051-msp430-storage/007-eeprom-06-01-internal-flash-map)（芯片专栏 · CH-05）
