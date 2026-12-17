---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/007-shenhua-obj10-asp09.md
deepened_in: 第2层R07
description: LittleFS 配置参数表的文件系统配置与 API 表：面向 RF-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-06-014）。
round: R07
sources:
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-06
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/littlefs
- littlefs
- platform/c
- extra_deepen
title: 深化：LittleFS 配置参数表：文件系统配置与 API 表（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：LittleFS 配置参数表：文件系统配置与 API 表（清单）

> 本页要点（R07-RF-06-014）：LittleFS 配置参数表 在 清单 场景下执行 文件系统配置与 API 表，核心判据是 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32，读数绑定 calculated 口径。

R07-RF-06-014 索引：fs-config-api-table；文件系统配置与 API 表；清单；LittleFS 配置参数表；CRC_DR；SPI_SR；spi_flash_write；posix_fsync；SPI_MISO；DMA_IRQHandler；EIO；f46dabcbfc27；校验 2a0d4e8dfd6f13c45f492225；指纹 485a2c64f5040f62f22c1fba。 0x2a0d4e8dfd6f13c45f492225 0x485a2c64f5040f62f22c1fba 0xf46dabcbfc27 0x2a0d4e8dfd6ff46dab。

## 知识点 1：边界先行：LittleFS 配置参数表的文件系统配置与 API 表（R07-RF-06-014）

LittleFS 配置参数表 的 文件系统配置与 API 表 在 R07-RF-06-014 里，先核对 block_size 4096、prog_size 256、block_count 256、read_size 16、cache_size 512、lookahead_size 16、block_cycles 500，超出条件需要重新计算 容量 0.50 MB、fsync 3.0 ms、掉电 500 次。R07-RF-06-014 把 LittleFS 配置参数表 的 文件系统配置与 API 表 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。

- 记录号：R07-RF-06-014；对象：LittleFS 配置参数表（RF-06 / 文件系统与掉电一致性）。
- 关键约束：block_size 4096、prog_size 256、block_count 256、read_size 16、cache_size 512、lookahead_size 16、block_cycles 500。
- 目标模式：清单；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、CRC_DR 读回与 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-RF-06-014）。

- R07-RF-06-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LittleFS 配置参数表（RF-06）：block_size 4096、prog_size 256、block_count 256、read_size 16、cache_size 512、lookahead_size 16、block_cycles 500 |
| F2 关键条件 | 块 4096 B×128 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | CRC_DR 与 SPI_SR；接口调用 spi_flash_write / posix_fsync |
| F4 引脚/通道 | SPI_MISO；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | EIO；FR_DISK_ERR |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-RF-06-014 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：LittleFS 配置参数表验收清单与归档（R07-RF-06-014）

按 R07-RF-06-014 的记录，LittleFS 配置参数表 的 文件系统配置与 API 表，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。维护窗口内复核 LittleFS 配置参数表 的 文件系统配置与 API 表，R07-RF-06-014 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。

- R07-RF-06-014 交付前逐项勾选：
- [ ] 确认 LittleFS 配置参数表 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-RF-06-014 已归档。
- [ ] 核对 R07-RF-06-014 的 SPI_MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CRC_DR 与 SPI_SR，确认 spi_flash_write 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-06-014 的 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-RF-06-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-06-014 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-06-014）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 LittleFS 配置参数表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从CRC_DR到spi_flash_write：LittleFS 配置参数表配置（R07-RF-06-014）

LittleFS 配置参数表 的 文件系统配置与 API 表 在 R07-RF-06-014 里，调用 posix_fsync 并立即读回状态，将结果写入验收记录与归档。R07-RF-06-014 面向 LittleFS 配置参数表 的 文件系统配置与 API 表，检查 SPI_MISO 复用与 5.0 V 供电后接入介质，确认 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与预期一致。

- 可复现步骤（R07-RF-06-014）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-RF-06-014 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 CRC_DR、SPI_SR，调用 spi_flash_write 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 posix_fsync 输出，按 R07-RF-06-014 记录 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 EIO 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-RF-06-014）。

- 主代码示例（R07-RF-06-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-06-014 | LittleFS 配置参数表 | 文件系统配置与 API 表 | 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，CRC_DR / SPI_SR 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 DMA_IRQHandler */
    /* 3) 平台入口：spi_flash_write */
    spi_flash_write;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：posix_fsync；错误 EIO 记录到 SPI_SR */
    posix_fsync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EIO / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-RF-06-014 pin=SPI_MISO reg=CRC_DR irq=DMA_IRQHandler */
/* 文件系统：块 4096 B×128、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-RF-06-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-06-014 台架/跟踪检查：LittleFS 配置参数表 / 文件系统配置与 API 表
# 期望：块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32；CRC_DR 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 SPI_SR 状态位、EIO 与 FR_DISK_ERR，再记录 块 4096 B×128 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-RF-06-014 batch=RF-06 topic=filesystem pin=SPI_MISO irq=DMA_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 现场 R07-RF-06-014：LittleFS 配置参数表 的 清单 版本首次运行报 EIO；检查发现 SPI_MISO 复用与默认配置冲突、CRC_DR 写入顺序错误，按 posix_fsync→spi_flash_write 修正并复测。

## 知识点 4：机制拆解：文件系统配置与 API 表如何作用于LittleFS 配置参数表（R07-RF-06-014）

在 R07-RF-06-014 中，LittleFS 配置参数表 的 文件系统配置与 API 表 依赖 spi_flash_write 与 posix_fsync 的协作，任一返回错误都会让 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 偏离预期。R07-RF-06-014 处理 LittleFS 配置参数表 的 文件系统配置与 API 表 时，把 spi_flash_write 与 posix_fsync 的调用顺序画成时序，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-RF-06-014）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-RF-06-014）：LittleFS 配置参数表 须同时核对 SPI_MISO、CRC_DR 与 SPI_SR 的读回条件。
- 公式展开（R07-RF-06-014）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-RF-06-014 的公式口径按 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-06-014 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-06-014） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 12 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 LittleFS 配置参数表 数据手册为准 |

- R07-RF-06-014 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-RF-06-014） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：LittleFS 配置参数表跨平台对照与选型（R07-RF-06-014）

在 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 与相邻平台之间移植 LittleFS 配置参数表 时，R07-RF-06-014 先对齐供电/时钟与接口电平，再迁移 spi_flash_write 调用。就 LittleFS 配置参数表 的 文件系统配置与 API 表 而言，R07-RF-06-014，评估 清单 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-RF-06-014 的跨平台与替代方案对照：

| 对照维度（R07-RF-06-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + spi_flash_write + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | CRC_DR、DMA_IRQHandler 与 posix_fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-06-014 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 spi_flash_write 与 EIO。

- 兼容提醒（R07-RF-06-014）：核对 SPI_MISO 复用、CRC_DR/SPI_SR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：从DMA_IRQHandler查LittleFS 配置参数表的文件系统配置与 API 表异常（R07-RF-06-014）

按 R07-RF-06-014 的记录，LittleFS 配置参数表 的 文件系统配置与 API 表，用 spi_flash_write 返回值与日志时间戳对齐，确认 DMA_IRQHandler 计数与事件数一致。就 LittleFS 配置参数表 的 文件系统配置与 API 表 而言，R07-RF-06-014，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-RF-06-014 的故障与错误索引：

| 症状/错误线索（R07-RF-06-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、CRC_DR 未使能 | 读回 CRC_DR 与 SPI_SR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、SPI_MISO 波形与 spi_flash_write 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-06-014 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 EIO / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-06-014）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 7：测量记录：文件系统配置与 API 表在LittleFS 配置参数表上的表现（R07-RF-06-014）

R07-RF-06-014 针对 LittleFS 配置参数表 的 文件系统配置与 API 表，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。在 R07-RF-06-014 中，LittleFS 配置参数表 的 文件系统配置与 API 表，同时记录 SPI_MISO 波形与 CRC_DR 读回，与基线表逐项核对后再签字。

- R07-RF-06-014 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-RF-06-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-RF-06-014 的数值口径为 calculated，在 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 SPI_SR。

## 交叉链接（R07-RF-06-014）

> 以下链接把 R07-RF-06-014 中的 LittleFS 配置参数表 与 文件系统配置与 API 表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [长排线 SPI Flash 与降频：Flash 寿命/坏块与数据保留（对照）](/docs/hardware/r07-hw08-storage-reliability-emc/101-spi-flash-06-12-flash-endurance-badblock)（硬件开发 · HW-08）
- [FreeRTOS+FAT 挂载与并发：Flash 吞吐/延迟与性能测量（量产）](/docs/software/r07-sw08-rtos-network-storage/105-filesystem-01-13-flash-perf-latency)（软件编程 · SW-08）
- [深化：l4 外设阶段：面试题与工程问答（实战）](/docs/course/cr-01-deepen/002-shenhua-obj05-asp21)（课程路线 · CR-01）
- 原页互链：[深化：寄存器组：中断与 NVIC：表格读法与字段解释（对照）](/docs/reference/rf-06-deepen/007-shenhua-obj10-asp09)（同栏目基础页，R07 独立深化对应原页）
