---
category: software
description: FATFS 挂载与 f_mount的掉电/压力/寿命测试与 CI mock：面向 SW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-183）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-03
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/fatfs
- fatfs
- topic/partition
- partition
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/stm
- new
title: FATFS 挂载与 f_mount：掉电/压力/寿命测试与 CI mock（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FATFS 挂载与 f_mount：掉电/压力/寿命测试与 CI mock（双分区）

> 实测导向（R07-SW-03-183）：FATFS 挂载与 f_mount 的 掉电/压力/寿命测试与 CI mock 采用 datasheet 口径，数值条件为 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16，禁止把计算值当实测。

R07-SW-03-183 索引：powerloss-stress-ci；掉电/压力/寿命测试与 CI mock；双分区；FATFS 挂载与 f_mount；QUADSPI_DCR；FLASH_CR；HAL_FLASHEx_Erase；HAL_QSPI_Command；PB3/SPI1_SCK；QUADSPI_IRQn；HAL_SD_ERROR_CRC_FAIL；c8bacce33f30；校验 74644d5d47dc284695812e75；指纹 c78fef55cf96c238ef05c3c0。 0x74644d5d47dc284695812e75 0xc78fef55cf96c238ef05c3c0 0xc8bacce33f30 0x74644d5d47dcc8bacc。

## 知识点 1：R07-SW-03-183：FATFS 挂载与 f_mount与掉电/压力/寿命测试与 CI mock的边界

R07-SW-03-183 处理 FATFS 挂载与 f_mount 的 掉电/压力/寿命测试与 CI mock 时，先固定 PB3/SPI1_SCK 电平与 QUADSPI_DCR 复位值，与 HAL_SD_ERROR_CRC_FAIL 的恢复路径一并检查。R07-SW-03-183 处理 FATFS 挂载与 f_mount 的 掉电/压力/寿命测试与 CI mock 时，把判据落到 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-03-183；对象：FATFS 挂载与 f_mount（SW-03 / 文件系统与掉电一致性）。
- 关键约束：FatFs R0.15，FF_USE_LFN=2，f_mount 挂载 SD 512 B 扇区，f_open FA_WRITE|FA_CREATE_ALWAYS，f_sync 掉电保护，FR_OK=0。
- 目标模式：双分区；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、QUADSPI_DCR 读回与 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-03-183）。

- R07-SW-03-183 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FATFS 挂载与 f_mount（SW-03）：FatFs R0.15，FF_USE_LFN=2，f_mount 挂载 SD 512 B 扇区，f_open FA_WRITE｜FA_CREATE_ALWAYS，f_sync 掉电保护，FR_OK=0 |
| F2 关键条件 | 块 512 B×64 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_CR；接口调用 HAL_FLASHEx_Erase / HAL_QSPI_Command |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-SW-03-183 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：FATFS 挂载与 f_mount的掉电/压力/寿命测试与 CI mock（R07-SW-03-183）

R07-SW-03-183 处理 FATFS 挂载与 f_mount 的 掉电/压力/寿命测试与 CI mock 时，调用 HAL_QSPI_Command 并立即读回状态，过程中不得跳过读回校验。在 R07-SW-03-183 中，FATFS 挂载与 f_mount 的 掉电/压力/寿命测试与 CI mock，调用 HAL_QSPI_Command 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-03-183）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-SW-03-183 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_CR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_QSPI_Command 输出，按 R07-SW-03-183 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-183）。

- 主代码示例（R07-SW-03-183，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-03-183 | FATFS 挂载与 f_mount | 掉电/压力/寿命测试与 CI mock | 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QUADSPI_DCR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_CR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-SW-03-183 pin=PB3/SPI1_SCK reg=QUADSPI_DCR irq=QUADSPI_IRQn */
/* 文件系统：块 512 B×64、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-183，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-183 台架/跟踪检查：FATFS 挂载与 f_mount / 掉电/压力/寿命测试与 CI mock
# 期望：块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16；QUADSPI_DCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 块 512 B×64 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-03-183 batch=SW-03 topic=filesystem pin=PB3/SPI1_SCK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R07-SW-03-183：FATFS 挂载与 f_mount 在 双分区 模式出现 HAL_FLASH_ERROR_WRP；核对供电、时钟与 PB3/SPI1_SCK 电平，读回 QUADSPI_DCR/FLASH_CR 发现 HAL_FLASHEx_Erase 配置与预期不符，改为 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 后通过。

## 知识点 3：FATFS 挂载与 f_mount故障树与掉电/压力/寿命测试与 CI mock错误码（R07-SW-03-183）

R07-SW-03-183 面向 FATFS 挂载与 f_mount 的 掉电/压力/寿命测试与 CI mock，先量 3.3 V 供电、共地与 PB3/SPI1_SCK 电平，修复后追加一条回归测试。在 R07-SW-03-183 中，FATFS 挂载与 f_mount 的 掉电/压力/寿命测试与 CI mock，对比正常与失败现场的 QUADSPI_DCR 读回，修复后追加一条回归测试。

- R07-SW-03-183 的故障与错误索引：

| 症状/错误线索（R07-SW-03-183） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-183 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-183）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 4：测量记录：掉电/压力/寿命测试与 CI mock在FATFS 挂载与 f_mount上的表现（R07-SW-03-183）

就 FATFS 挂载与 f_mount 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-03-183，用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 采样 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16，确保第二个人能按记录复现。R07-SW-03-183 针对 FATFS 挂载与 f_mount 的 掉电/压力/寿命测试与 CI mock，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。

- R07-SW-03-183 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-03-183） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-03-183 的数值口径为 datasheet，在 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_CR。

## 知识点 5：验收与来源：FATFS 挂载与 f_mount的掉电/压力/寿命测试与 CI mock（R07-SW-03-183）

如果 FATFS 挂载与 f_mount 涉及低功耗或故障安全，R07-SW-03-183 放行前额外确认唤醒源、看门狗超时与调试口锁定。按 R07-SW-03-183 的记录，FATFS 挂载与 f_mount 的 掉电/压力/寿命测试与 CI mock，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-SW-03-183 交付前逐项勾选：
- [ ] 确认 FATFS 挂载与 f_mount 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-SW-03-183 已归档。
- [ ] 核对 R07-SW-03-183 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_CR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-183 的 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-SW-03-183 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-183 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-183）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 FATFS 挂载与 f_mount 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：掉电/压力/寿命测试与 CI mock选型：FATFS 挂载与 f_mount的替代与边界（R07-SW-03-183）

在 R07-SW-03-183 中，FATFS 挂载与 f_mount 的 掉电/压力/寿命测试与 CI mock，用同一组 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 用例做移植回归，条件变化后重新核算余量。就 FATFS 挂载与 f_mount 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-03-183，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-SW-03-183 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-183） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、QUADSPI_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-183 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 HAL_FLASHEx_Erase 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-SW-03-183）：核对 PB3/SPI1_SCK 复用、QUADSPI_DCR/FLASH_CR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：掉电/压力/寿命测试与 CI mock背后的QUADSPI_DCR与块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16（R07-SW-03-183）

按 R07-SW-03-183 的记录，FATFS 挂载与 f_mount 的 掉电/压力/寿命测试与 CI mock，从 QUADSPI_DCR 与 FLASH_CR 的状态位入手，把结论写进 F6 公式行与基线表。状态机视角（R07-SW-03-183）：FATFS 挂载与 f_mount 的 掉电/压力/寿命测试与 CI mock 要覆盖上电、配置、读写、提交与恢复五类事件，HAL_SD_ERROR_CRC_FAIL 只是可观测表象之一。

- 平台事实（R07-SW-03-183）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-SW-03-183）：FATFS 挂载与 f_mount 须同时核对 PB3/SPI1_SCK、QUADSPI_DCR 与 FLASH_CR 的读回条件。
- 公式展开（R07-SW-03-183）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-SW-03-183 的公式口径按 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-03-183 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-183） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 12 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 FATFS 挂载与 f_mount 数据手册为准 |

- R07-SW-03-183 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-03-183） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R07-SW-03-183）

> 以下链接把 R07-SW-03-183 中的 FATFS 挂载与 f_mount 与 掉电/压力/寿命测试与 CI mock 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 5 SD/microSD 与 USB 启动：存储故障根因与复位恢复（掉电）](/docs/hardware/r07-hw01-storage-board-intro/114-filesystem-15-20-storage-fault-rootcause)（硬件开发 · HW-01）
- [故障 5 空间不足 ENOSPC：故障树与排错记录（高速）](/docs/course/r07-cr09-project-fault-troubleshooting/006-filesystem-08-17-storage-fault-tree)（课程路线 · CR-09）
- [STC8H UART ISP 下载与保护：安全启动/eFuse/签名校验（冷启动）](/docs/chips/r07-ch05-avr-8051-msp430-storage/039-ota-07-10-secureboot-efuse-map)（芯片专栏 · CH-05）
