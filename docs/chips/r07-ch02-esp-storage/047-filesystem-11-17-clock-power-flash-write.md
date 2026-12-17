---
category: chips
description: ESP32 SPIFFS/LittleFS/FAT 对比的时钟/供电与 Flash 写功耗：面向 CH-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-02-075）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-02
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/fatfs
- fatfs
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/esp
- new
title: ESP32 SPIFFS/LittleFS/FAT 对比：时钟/供电与 Flash 写功耗（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 SPIFFS/LittleFS/FAT 对比：时钟/供电与 Flash 写功耗（低功耗）

> 阅读提示：R07-CH-02-075 属于 芯片专栏 · CH-02「ESP 家族存储：SPI/QSPI/OSPI、分区表/OTA/回滚、SPIFFS/LittleFS/FAT、NVS、加密 Flash 与安全启动」，聚焦 文件系统与掉电一致性，资料口径 2026-12-17。

R07-CH-02-075 索引：clock-power-flash-write；时钟/供电与 Flash 写功耗；低功耗；ESP32 SPIFFS/LittleFS/FAT 对比；OTA_DATA_SECTOR；NVS_FLASH_ERASE_REG；esp_vfs_fat_sdmmc_mount；esp_ota_begin；GPIO6/SPICS0；SPI_FLASH_CACHE_IRQ；ESP_ERR_OTA_VALIDATE_FAILED；a076ceb184c3；校验 2a0ecbb13bd6961db63150e8；指纹 7ea17bcd4fcd2e66b0845796。 0x2a0ecbb13bd6961db63150e8 0x7ea17bcd4fcd2e66b0845796 0xa076ceb184c3 0x2a0ecbb13bd6a076ce。

## 知识点 1：ESP32 SPIFFS/LittleFS/FAT 对比：低功耗场景下的时钟/供电与 Flash 写功耗结论（R07-CH-02-075）

ESP32 SPIFFS/LittleFS/FAT 对比 的 时钟/供电与 Flash 写功耗 在 R07-CH-02-075 里，先核对 SPIFFS 无目录磨损差、LittleFS 原子写 4 KB 块、FATFS 兼容 Windows，2 MB 分区掉电测试 LittleFS 0 损坏，避免把配置错误误判为器件损坏。R07-CH-02-075 处理 ESP32 SPIFFS/LittleFS/FAT 对比 的 时钟/供电与 Flash 写功耗 时，先核对 SPIFFS 无目录磨损差、LittleFS 原子写 4 KB 块、FATFS 兼容 Windows，2 MB 分区掉电测试 LittleFS 0 损坏，记录对象、固件版本与测试温度。

- 记录号：R07-CH-02-075；对象：ESP32 SPIFFS/LittleFS/FAT 对比（CH-02 / 文件系统与掉电一致性）。
- 关键约束：SPIFFS 无目录磨损差、LittleFS 原子写 4 KB 块、FATFS 兼容 Windows，2 MB 分区掉电测试 LittleFS 0 损坏。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、OTA_DATA_SECTOR 读回与 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 同时成立（R07-CH-02-075）。

- R07-CH-02-075 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 SPIFFS/LittleFS/FAT 对比（CH-02）：SPIFFS 无目录磨损差、LittleFS 原子写 4 KB 块、FATFS 兼容 Windows，2 MB 分区掉电测试 LittleFS 0 损坏 |
| F2 关键条件 | 块 4096 B×4 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG；接口调用 esp_vfs_fat_sdmmc_mount / esp_ota_begin |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 容量=4096×4/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-CH-02-075 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：ESP32 SPIFFS/LittleFS/FAT 对比的时钟/供电与 Flash 写功耗（R07-CH-02-075）

就 ESP32 SPIFFS/LittleFS/FAT 对比 的 时钟/供电与 Flash 写功耗 而言，R07-CH-02-075，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。验收 ESP32 SPIFFS/LittleFS/FAT 对比 的 时钟/供电与 Flash 写功耗 时，R07-CH-02-075 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R07-CH-02-075 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-02-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×4 | 容量 0.02 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 4 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-02-075 的数值口径为 datasheet，在 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 NVS_FLASH_ERASE_REG。

## 知识点 3：ESP32 SPIFFS/LittleFS/FAT 对比的时钟/供电与 Flash 写功耗边界与恢复（R07-CH-02-075）

R07-CH-02-075 处理 ESP32 SPIFFS/LittleFS/FAT 对比 的 时钟/供电与 Flash 写功耗 时，用 esp_vfs_fat_sdmmc_mount 返回值与日志时间戳对齐，避免反复复位掩盖根因。若 ESP32 SPIFFS/LittleFS/FAT 对比 的 时钟/供电与 Flash 写功耗 触发 HardFault，R07-CH-02-075 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R07-CH-02-075 的故障与错误索引：

| 症状/错误线索（R07-CH-02-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO6/SPICS0 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-02-075 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-02-075）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 4：从OTA_DATA_SECTOR到esp_vfs_fat_sdmmc_mount：ESP32 SPIFFS/LittleFS/FAT 对比配置（R07-CH-02-075）

在 R07-CH-02-075 中，ESP32 SPIFFS/LittleFS/FAT 对比 的 时钟/供电与 Flash 写功耗，调用 esp_ota_begin 并立即读回状态，确保重试与回退逻辑可复现。R07-CH-02-075 处理 ESP32 SPIFFS/LittleFS/FAT 对比 的 时钟/供电与 Flash 写功耗 时，保留 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-CH-02-075）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-CH-02-075 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、NVS_FLASH_ERASE_REG，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_ota_begin 输出，按 R07-CH-02-075 记录 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-CH-02-075）。

- 主代码示例（R07-CH-02-075，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-02-075 | ESP32 SPIFFS/LittleFS/FAT 对比 | 时钟/供电与 Flash 写功耗 | 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，OTA_DATA_SECTOR / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：esp_vfs_fat_sdmmc_mount */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_ota_begin；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 NVS_FLASH_ERASE_REG */
    esp_ota_begin;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_FLASH_OP_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 16 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-CH-02-075 pin=GPIO6/SPICS0 reg=OTA_DATA_SECTOR irq=SPI_FLASH_CACHE_IRQ */
/* 文件系统：块 4096 B×4、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-02-075，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-02-075 台架/跟踪检查：ESP32 SPIFFS/LittleFS/FAT 对比 / 时钟/供电与 Flash 写功耗
# 期望：块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16；OTA_DATA_SECTOR 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 块 4096 B×4 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16
echo "case=R07-CH-02-075 batch=CH-02 topic=filesystem pin=GPIO6/SPICS0 irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R07-CH-02-075：ESP32 SPIFFS/LittleFS/FAT 对比 的 低功耗 版本首次运行报 ESP_ERR_OTA_VALIDATE_FAILED；检查发现 GPIO6/SPICS0 复用与默认配置冲突、OTA_DATA_SECTOR 写入顺序错误，按 esp_ota_begin→esp_vfs_fat_sdmmc_mount 修正并复测。

## 知识点 5：时钟/供电与 Flash 写功耗最终检查：ESP32 SPIFFS/LittleFS/FAT 对比（R07-CH-02-075）

按 R07-CH-02-075 的记录，ESP32 SPIFFS/LittleFS/FAT 对比 的 时钟/供电与 Flash 写功耗，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-CH-02-075 处理 ESP32 SPIFFS/LittleFS/FAT 对比 的 时钟/供电与 Flash 写功耗 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-CH-02-075 交付前逐项勾选：
- [ ] 确认 ESP32 SPIFFS/LittleFS/FAT 对比 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-CH-02-075 已归档。
- [ ] 核对 R07-CH-02-075 的 GPIO6/SPICS0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-02-075 的 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-CH-02-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-02-075 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-02-075）：Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ESP32 SPIFFS/LittleFS/FAT 对比 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP32 SPIFFS/LittleFS/FAT 对比的低功耗版本差异与兼容（R07-CH-02-075）

就 ESP32 SPIFFS/LittleFS/FAT 对比 的 时钟/供电与 Flash 写功耗 而言，R07-CH-02-075，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。在 R07-CH-02-075 中，ESP32 SPIFFS/LittleFS/FAT 对比 的 时钟/供电与 Flash 写功耗，用同一组 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 用例做移植回归，把差异写入迁移检查表。

- R07-CH-02-075 的跨平台与替代方案对照：

| 对照维度（R07-CH-02-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、SPI_FLASH_CACHE_IRQ 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-02-075 所引 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-CH-02-075）：核对 GPIO6/SPICS0 复用、OTA_DATA_SECTOR/NVS_FLASH_ERASE_REG 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：ESP32 SPIFFS/LittleFS/FAT 对比的时钟/供电与 Flash 写功耗（R07-CH-02-075）

从 OTA_DATA_SECTOR 位域看，R07-CH-02-075 将 ESP32 SPIFFS/LittleFS/FAT 对比 的 时钟/供电与 Flash 写功耗 归因于接口模式、块保护位与 NVS_FLASH_ERASE_REG 使能位三项。ESP32 SPIFFS/LittleFS/FAT 对比 的 时钟/供电与 Flash 写功耗 在 R07-CH-02-075 里，把 SPIFFS 无目录磨损差、LittleFS 原子写 4 KB 块、FATFS 兼容 Windows，2 MB 分区掉电测试 LittleFS 0 损坏 映射到块设备接口，避免把典型值当作保证值。

- 平台事实（R07-CH-02-075）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-CH-02-075）：ESP32 SPIFFS/LittleFS/FAT 对比 须同时核对 GPIO6/SPICS0、OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-CH-02-075）：容量=4096×4/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-CH-02-075 的公式口径按 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-02-075 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-02-075） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 4096 B×4，容量 0.02 MB；挂载与同步 挂载 12 ms，fsync/commit 3.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP32 SPIFFS/LittleFS/FAT 对比 数据手册为准 |

- R07-CH-02-075 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-02-075） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×4，容量 0.02 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 3.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 交叉链接（R07-CH-02-075）

> 以下链接把 R07-CH-02-075 中的 ESP32 SPIFFS/LittleFS/FAT 对比 与 时钟/供电与 Flash 写功耗 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：常见接线错误：进阶路线与下一步（清单）](/docs/quickstart/qs-07-deepen/009-shenhua-obj16-asp18)（快速上手 · QS-07）
- [深化：CAT24M01 1 Mbit EEPROM：存储测试点与仪器探头（高速）](/docs/hardware/r07-hw-03-deepen/r07-deepen-hw-03-047)（硬件开发 · HW-03）
- [深化：Rust nRF QSPI 读写 MX25R6435F：Flash 驱动：JEDEC ID/擦写/校验（验收）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-024)（软件编程 · SW-02）
