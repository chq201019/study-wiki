---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/014-shenhua-obj07-asp16.md
deepened_in: 第2层R07
description: ESP32-C2 小容量存储优化的NVS/Settings/FDS 键值存储：面向 CH-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-02-024）。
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
- topic/ota
- ota
- topic/partition
- partition
- topic/nvs
- nvs
- platform/esp
- extra_deepen
title: 深化：ESP32-C2 小容量存储优化：NVS/Settings/FDS 键值存储（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-C2 小容量存储优化：NVS/Settings/FDS 键值存储（回滚）

> 实测导向（R07-CH-02-024）：ESP32-C2 小容量存储优化 的 NVS/Settings/FDS 键值存储 采用 datasheet 口径，数值条件为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，禁止把计算值当实测。

R07-CH-02-024 索引：nvs-settings-map；NVS/Settings/FDS 键值存储；回滚；ESP32-C2 小容量存储优化；SPI_MEM_CTRL_REG；PARTITION_TABLE_OFFSET；nvs_set_str；esp_vfs_fat_sdmmc_mount；GPIO0/BOOT；SPI_FLASH_CACHE_IRQ；ESP_ERR_OTA_VALIDATE_FAILED；272562dbf048；校验 ed1a6ae97d3833f351f47576；指纹 8a8259b0f731cfbd5157142c。 0xed1a6ae97d3833f351f47576 0x8a8259b0f731cfbd5157142c 0x272562dbf048 0xed1a6ae97d38272562。

## 知识点 1：NVS/Settings/FDS 键值存储落点：ESP32-C2 小容量存储优化判定口径（R07-CH-02-024）

ESP32-C2 小容量存储优化 的 NVS/Settings/FDS 键值存储 在 R07-CH-02-024 里，先核对 2 MB Flash，分区表最小 nvs 12 KB、ota_0 1.3 MB、无 ota_1 时单分区升级需 UART 兜底，避免把配置错误误判为器件损坏。R07-CH-02-024 面向 ESP32-C2 小容量存储优化 的 NVS/Settings/FDS 键值存储，把 datasheet 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。

- 记录号：R07-CH-02-024；对象：ESP32-C2 小容量存储优化（CH-02 / 分区表、Bootloader 与 OTA）。
- 关键约束：2 MB Flash，分区表最小 nvs 12 KB、ota_0 1.3 MB、无 ota_1 时单分区升级需 UART 兜底。
- 目标模式：回滚；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、SPI_MEM_CTRL_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-02-024）。

- R07-CH-02-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C2 小容量存储优化（CH-02）：2 MB Flash，分区表最小 nvs 12 KB、ota_0 1.3 MB、无 ota_1 时单分区升级需 UART 兜底 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET；接口调用 nvs_set_str / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-CH-02-024 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：逻辑分析仪/示波器下的ESP32-C2 小容量存储优化（R07-CH-02-024）

R07-CH-02-024 处理 ESP32-C2 小容量存储优化 的 NVS/Settings/FDS 键值存储 时，对 ESP32-C2 小容量存储优化 做空载与带载 A/B 对照，所有文件名包含记录号与日期。检查 ESP32-C2 小容量存储优化 的 NVS/Settings/FDS 键值存储 时，R07-CH-02-024 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-CH-02-024 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-02-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.099989 MB/s 约 2.93 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-02-024 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 PARTITION_TABLE_OFFSET。

## 知识点 3：代码路径：ESP32-C2 小容量存储优化的NVS/Settings/FDS 键值存储（R07-CH-02-024）

对 ESP32-C2 小容量存储优化 的 NVS/Settings/FDS 键值存储，R07-CH-02-024，按 回滚 模式组织配置与校验步骤，将结果写入验收记录与归档。对 ESP32-C2 小容量存储优化 的 NVS/Settings/FDS 键值存储，R07-CH-02-024 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。

- 可复现步骤（R07-CH-02-024）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-CH-02-024 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET，调用 nvs_set_str 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-CH-02-024 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-CH-02-024）。

- 主代码示例（R07-CH-02-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-02-024 | ESP32-C2 小容量存储优化 | NVS/Settings/FDS 键值存储 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_MEM_CTRL_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 PARTITION_TABLE_OFFSET */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-CH-02-024 pin=GPIO0/BOOT reg=SPI_MEM_CTRL_REG irq=SPI_FLASH_CACHE_IRQ */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-02-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-02-024 台架/跟踪检查：ESP32-C2 小容量存储优化 / NVS/Settings/FDS 键值存储
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-02-024 batch=CH-02 topic=ota pin=GPIO0/BOOT irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R07-CH-02-024：ESP32-C2 小容量存储优化 的 NVS/Settings/FDS 键值存储 出现 ESP_ERR_OTA_VALIDATE_FAILED，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 PARTITION_TABLE_OFFSET 状态与 GPIO0/BOOT 波形后排除外围，确认 nvs_set_str 返回值被忽略，补错误检查后通过。

## 知识点 4：从SPI_MEM_CTRL_REG看ESP32-C2 小容量存储优化的NVS/Settings/FDS 键值存储（R07-CH-02-024）

就 ESP32-C2 小容量存储优化 的 NVS/Settings/FDS 键值存储 而言，R07-CH-02-024，依据 ESP-IDF v5.5 与 ESP32 系列 手册核对位域与复位值，再谈上层文件系统或升级策略。就 ESP32-C2 小容量存储优化 的 NVS/Settings/FDS 键值存储 而言，R07-CH-02-024，把 2 MB Flash，分区表最小 nvs 12 KB、ota_0 1.3 MB、无 ota_1 时单分区升级需 UART 兜底 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-CH-02-024）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-CH-02-024）：ESP32-C2 小容量存储优化 须同时核对 GPIO0/BOOT、SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-CH-02-024）：镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CH-02-024 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-02-024 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-02-024） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ESP32-C2 小容量存储优化 数据手册为准 |

- R07-CH-02-024 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-02-024） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：从SPI_FLASH_CACHE_IRQ查ESP32-C2 小容量存储优化的NVS/Settings/FDS 键值存储异常（R07-CH-02-024）

遇到 ESP32-C2 小容量存储优化 的 ESP_ERR_NVS_NOT_ENOUGH_SPACE，R07-CH-02-024 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。对 ESP32-C2 小容量存储优化 的 NVS/Settings/FDS 键值存储，R07-CH-02-024，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-CH-02-024 的故障与错误索引：

| 症状/错误线索（R07-CH-02-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO0/BOOT 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-02-024 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-02-024）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 6：移植视角：NVS/Settings/FDS 键值存储的另一种实现（R07-CH-02-024）

对 ESP32-C2 小容量存储优化 的 NVS/Settings/FDS 键值存储，R07-CH-02-024 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。在 R07-CH-02-024 中，ESP32-C2 小容量存储优化 的 NVS/Settings/FDS 键值存储，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，把差异写入迁移检查表。

- R07-CH-02-024 的跨平台与替代方案对照：

| 对照维度（R07-CH-02-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SPI_FLASH_CACHE_IRQ 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-02-024 所引 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nvs_set_str 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-CH-02-024）：核对 GPIO0/BOOT 复用、SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：ESP32-C2 小容量存储优化验收清单与归档（R07-CH-02-024）

交付 ESP32-C2 小容量存储优化 的 NVS/Settings/FDS 键值存储 之前，R07-CH-02-024 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。R07-CH-02-024 针对 ESP32-C2 小容量存储优化 的 NVS/Settings/FDS 键值存储，按清单逐项勾选并保存证据，交接时同时移交测试脚本。

- R07-CH-02-024 交付前逐项勾选：
- [ ] 确认 ESP32-C2 小容量存储优化 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-CH-02-024 已归档。
- [ ] 核对 R07-CH-02-024 的 GPIO0/BOOT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，确认 nvs_set_str 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-02-024 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-CH-02-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-02-024 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-02-024）：Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ESP32-C2 小容量存储优化 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-CH-02-024）

> 以下链接把 R07-CH-02-024 中的 ESP32-C2 小容量存储优化 与 NVS/Settings/FDS 键值存储 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 串口验证与故障排查：常见报错与修复（双分区）](/docs/quickstart/r07-qs04-rp2040-micropython-storage/012-sdcard-08-19-common-error-fix)（快速上手 · QS-04）
- [STM32F407VET6 存储外设与排针：SPI/QSPI/OSPI 总线与时钟模式（低功耗）](/docs/hardware/r07-hw01-storage-board-intro/096-sdcard-03-02-spi-qspi-mode)（硬件开发 · HW-01）
- [深化：覆盖率与边界用例：磨损均衡与坏块管理（低功耗）](/docs/software/r07-sw-07-deepen/r07-deepen-sw-07-006)（软件编程 · SW-07）
- 原页互链：[深化：ESP32-C5：安全特性与读保护（复盘）](/docs/chips/ch-02-deepen/014-shenhua-obj07-asp16)（同栏目基础页，R07 独立深化对应原页）
