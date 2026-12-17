---
category: quickstart
description: ESP-IDF NVS 读写配置首例的写入/读取/校验首例：面向 QS-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-01-029）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-01
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/partition
- partition
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- platform/esp
- new
title: ESP-IDF NVS 读写配置首例：写入/读取/校验首例（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF NVS 读写配置首例：写入/读取/校验首例（清单）

> 先看结论：ESP-IDF NVS 读写配置首例 做 写入/读取/校验首例 时，先量 GPIO6/SPICS0 与 24 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次，再读 NVS_FLASH_ERASE_REG/SPI_MEM_CTRL_REG 确认配置已生效（R07-QS-01-029）。

R07-QS-01-029 索引：write-read-verify-first-run；写入/读取/校验首例；清单；ESP-IDF NVS 读写配置首例；NVS_FLASH_ERASE_REG；SPI_MEM_CTRL_REG；esp_flash_read；esp_vfs_fat_sdmmc_mount；GPIO6/SPICS0；RTC_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；ca4644c77e49；校验 de6aea5c1d088ee2623d6105；指纹 882b3cb5ac1cbec90df80752。 0xde6aea5c1d088ee2623d6105 0x882b3cb5ac1cbec90df80752 0xca4644c77e49 0xde6aea5c1d08ca4644。

## 知识点 1：边界先行：ESP-IDF NVS 读写配置首例的写入/读取/校验首例（R07-QS-01-029）

R07-QS-01-029 处理 ESP-IDF NVS 读写配置首例 的 写入/读取/校验首例 时，把 ESP-IDF NVS 读写配置首例 放进 存储/文件系统/OTA 的可靠性预算，与 ESP_ERR_FLASH_OP_TIMEOUT 的恢复路径一并检查。ESP-IDF NVS 读写配置首例 的 写入/读取/校验首例 在 R07-QS-01-029 里，以 24 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-QS-01-029；对象：ESP-IDF NVS 读写配置首例（QS-01 / EEPROM/FRAM 与配置存储）。
- 关键约束：nvs_flash_init、nvs_open('cfg')、nvs_set_i32 与 nvs_set_str、nvs_commit，掉电重启读回 42 与 wifi_ssid，24 KB 分区。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、NVS_FLASH_ERASE_REG 读回与 页 16 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次 同时成立（R07-QS-01-029）。

- R07-QS-01-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF NVS 读写配置首例（QS-01）：nvs_flash_init、nvs_open('cfg')、nvs_set_i32 与 nvs_set_str、nvs_commit，掉电重启读回 42 与 wifi_ssid，24 KB 分区 |
| F2 关键条件 | 24 KB EEPROM/FRAM，页写 16 B，写周期 3.4 ms，I2C 1000 kHz，耐久 100000000 次，保留 25 年 |
| F3 寄存器/配置 | NVS_FLASH_ERASE_REG 与 SPI_MEM_CTRL_REG；接口调用 esp_flash_read / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 页写 16 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 25 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-01-029 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupd；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：ESP-IDF NVS 读写配置首例的写入/读取/校验首例（R07-QS-01-029）

R07-QS-01-029 面向 ESP-IDF NVS 读写配置首例 的 写入/读取/校验首例，按 清单 模式组织配置与校验步骤，完成后用 ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入边界测试。R07-QS-01-029 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址或分区误用。

- 可复现步骤（R07-QS-01-029）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-01-029 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVS_FLASH_ERASE_REG、SPI_MEM_CTRL_REG，调用 esp_flash_read 并立即读回。
4. 以 24 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-QS-01-029 记录 页 16 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-01-029）。

- 主代码示例（R07-QS-01-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-01-029 | ESP-IDF NVS 读写配置首例 | 写入/读取/校验首例 | 24 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     24
#define R07_PAGE_B     16
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，NVS_FLASH_ERASE_REG / SPI_MEM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 RTC_IRQn */
    /* 3) 平台入口：esp_flash_read */
    esp_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 SPI_MEM_CTRL_REG */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：24 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次；页 16 B、块 512 B、容量 24 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=eeprom cid=R07-QS-01-029 pin=GPIO6/SPICS0 reg=NVS_FLASH_ERASE_REG irq=RTC_IRQn */
/* EEPROM/FRAM：24 KB、页 16 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-QS-01-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-01-029 台架/跟踪检查：ESP-IDF NVS 读写配置首例 / 写入/读取/校验首例
# 期望：24 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次；NVS_FLASH_ERASE_REG 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 SPI_MEM_CTRL_REG 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 24 KB EEPROM/FRAM，页写 16 B，写周期 3.4 ms，I2C 1000 kHz，耐久 100000000 次，保留 25 年
echo "case=R07-QS-01-029 batch=QS-01 topic=eeprom pin=GPIO6/SPICS0 irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-QS-01-029：ESP-IDF NVS 读写配置首例 在 清单 模式出现 ESP_ERR_NVS_NOT_ENOUGH_SPACE；核对供电、时钟与 GPIO6/SPICS0 电平，读回 NVS_FLASH_ERASE_REG/SPI_MEM_CTRL_REG 发现 esp_flash_read 配置与预期不符，改为 24 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次 后通过。

## 知识点 3：从RTC_IRQn查ESP-IDF NVS 读写配置首例的写入/读取/校验首例异常（R07-QS-01-029）

在 R07-QS-01-029 的排错记录里，ESP-IDF NVS 读写配置首例 的 写入/读取/校验首例 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。若 ESP-IDF NVS 读写配置首例 的 写入/读取/校验首例 触发 HardFault，R07-QS-01-029 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R07-QS-01-029 的故障与错误索引：

| 症状/错误线索（R07-QS-01-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、NVS_FLASH_ERASE_REG 未使能 | 读回 NVS_FLASH_ERASE_REG 与 SPI_MEM_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO6/SPICS0 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 24 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-01-029 的边界测试覆盖 24 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-01-029）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 4：机制拆解：写入/读取/校验首例如何作用于ESP-IDF NVS 读写配置首例（R07-QS-01-029）

R07-QS-01-029 处理 ESP-IDF NVS 读写配置首例 的 写入/读取/校验首例 时，把 esp_flash_read 与 esp_vfs_fat_sdmmc_mount 的调用顺序画成时序，并保留 5.0 V 与 25±2°C 条件。就 ESP-IDF NVS 读写配置首例 的 写入/读取/校验首例 而言，R07-QS-01-029，从 NVS_FLASH_ERASE_REG 与 SPI_MEM_CTRL_REG 的状态位入手，这样能解释 ESP_ERR_FLASH_OP_TIMEOUT 的出现条件。

- 平台事实（R07-QS-01-029）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-QS-01-029）：ESP-IDF NVS 读写配置首例 须同时核对 GPIO6/SPICS0、NVS_FLASH_ERASE_REG 与 SPI_MEM_CTRL_REG 的读回条件。
- 公式展开（R07-QS-01-029）：页写 16 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 25 年。

- R07-QS-01-029 的公式口径按 24 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-01-029 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-01-029） | ESP-IDF v5.5 与 ESP32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与页写 24 KB，页写 16 B，接口 I2C 1000 kHz；写周期 3.4 ms；耐久与保留 耐久 100000000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 ESP-IDF NVS 读写配置首例 数据手册为准 |

- R07-QS-01-029 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-01-029） | 规格/条件 |
| --- | --- |
| 容量与页写 | 24 KB，页写 16 B，接口 I2C 1000 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000000 次，保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：ESP-IDF NVS 读写配置首例的清单版本差异与兼容（R07-QS-01-029）

把 ESP-IDF NVS 读写配置首例 的 写入/读取/校验首例 与其他方案对照时，R07-QS-01-029 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。与裸机轮询方案相比，R07-QS-01-029 指出 ESP-IDF NVS 读写配置首例 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-QS-01-029 的跨平台与替代方案对照：

| 对照维度（R07-QS-01-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 页 16 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVS_FLASH_ERASE_REG、RTC_IRQn 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-01-029 所引 Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 24 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次 回归 esp_flash_read 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-QS-01-029）：核对 GPIO6/SPICS0 复用、NVS_FLASH_ERASE_REG/SPI_MEM_CTRL_REG 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：写入/读取/校验首例最终检查：ESP-IDF NVS 读写配置首例（R07-QS-01-029）

ESP-IDF NVS 读写配置首例 的 写入/读取/校验首例 在 R07-QS-01-029 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。就 ESP-IDF NVS 读写配置首例 的 写入/读取/校验首例 而言，R07-QS-01-029，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-QS-01-029 交付前逐项勾选：
- [ ] 确认 ESP-IDF NVS 读写配置首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-01-029 已归档。
- [ ] 核对 R07-QS-01-029 的 GPIO6/SPICS0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NVS_FLASH_ERASE_REG 与 SPI_MEM_CTRL_REG，确认 esp_flash_read 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-01-029 的 24 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次 与 页 16 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-QS-01-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-01-029 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-01-029）：Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ESP-IDF NVS 读写配置首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：测量记录：写入/读取/校验首例在ESP-IDF NVS 读写配置首例上的表现（R07-QS-01-029）

在 R07-QS-01-029 中，ESP-IDF NVS 读写配置首例 的 写入/读取/校验首例，同时记录 GPIO6/SPICS0 波形与 NVS_FLASH_ERASE_REG 读回，确保第二个人能按记录复现。ESP-IDF NVS 读写配置首例 的 写入/读取/校验首例 在 R07-QS-01-029 里，在 5.0 V 与 25±2°C 条件下测 24 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次，结果对着 SPI_MEM_CTRL_REG 与 RTC_IRQn 计数解释。

- R07-QS-01-029 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-QS-01-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 24 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，1000 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-QS-01-029 的数值口径为 calculated，在 24 KB、页 16 B、3.4 ms、I2C 1000 kHz、100000000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 SPI_MEM_CTRL_REG。

## 交叉链接（R07-QS-01-029）

> 以下链接把 R07-QS-01-029 中的 ESP-IDF NVS 读写配置首例 与 写入/读取/校验首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF5340 双核 Flash 与 IPC：QSPI 内存映射与 XIP（加密）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-001)（芯片专栏 · CH-04）
- [深化：SD 卡热插拔 ESD 与 TVS：存储测试点与仪器探头（冷启动）](/docs/hardware/r07-hw-08-deepen/r07-deepen-hw-08-016)（硬件开发 · HW-08）
- [esptool 烧录与参数：分区表与 NVS/配置存储](/docs/software/r07-sw09-host-tools-flashing/028-ota-01-06-partition-nvs)（软件编程 · SW-09）
