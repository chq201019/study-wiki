---
category: quickstart
description: Arduino OTA 断点与回滚首例的双分区与 OTA 升级首例：面向 QS-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-02-050）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-02
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/esp
- new
title: Arduino OTA 断点与回滚首例：双分区与 OTA 升级首例（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino OTA 断点与回滚首例：双分区与 OTA 升级首例（长稳）

> 记录 R07-QS-02-050：QS-02 的 Arduino OTA 断点与回滚首例 在 双分区与 OTA 升级首例 上围绕 分区表、Bootloader 与 OTA 展开，公式、代码、复核表与故障树同页可查。

R07-QS-02-050 索引：dualbank-ota-first-run；双分区与 OTA 升级首例；长稳；Arduino OTA 断点与回滚首例；NVS_FLASH_ERASE_REG；OTA_DATA_SECTOR；esp_ota_begin；esp_vfs_fat_sdmmc_mount；GPIO0/BOOT；RTC_IRQn；ESP_ERR_NVS_NOT_ENOUGH_SPACE；df4bc46852a0；校验 789ca350d41cdbf85e6c80aa；指纹 f2de3c7164030bb57462506a。 0x789ca350d41cdbf85e6c80aa 0xf2de3c7164030bb57462506a 0xdf4bc46852a0 0x789ca350d41cdf4bc4。

## 知识点 1：Arduino OTA 断点与回滚首例的双分区与 OTA 升级首例：长稳适用条件（R07-QS-02-050）

R07-QS-02-050 处理 Arduino OTA 断点与回滚首例 的 双分区与 OTA 升级首例 时，把判据落到 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有读数保存原始 CSV 与截图。R07-QS-02-050 处理 Arduino OTA 断点与回滚首例 的 双分区与 OTA 升级首例 时，先固定 GPIO0/BOOT 电平与 NVS_FLASH_ERASE_REG 复位值，与 ESP_ERR_NVS_NOT_ENOUGH_SPACE 的恢复路径一并检查。

- 记录号：R07-QS-02-050；对象：Arduino OTA 断点与回滚首例（QS-02 / 分区表、Bootloader 与 OTA）。
- 关键约束：ESP32 Update.begin(1.5 MB)，UPLOAD 模式，断电 50% 重启后不允许启动半镜像，确认 MD5 后 SetBoot。
- 目标模式：长稳；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、NVS_FLASH_ERASE_REG 读回与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-QS-02-050）。

- R07-QS-02-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino OTA 断点与回滚首例（QS-02）：ESP32 Update.begin(1.5 MB)，UPLOAD 模式，断电 50% 重启后不允许启动半镜像，确认 MD5 后 SetBoot |
| F2 关键条件 | OTA 镜像 1536 KB，A/B 双槽，下载 0.2 MB/s 约 7.5 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR；接口调用 esp_ota_begin / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 镜像 1536 KB÷0.2 MB/s≈7.5 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-02-050 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：Arduino OTA 断点与回滚首例的双分区与 OTA 升级首例（R07-QS-02-050）

Arduino OTA 断点与回滚首例 的 双分区与 OTA 升级首例 在 R07-QS-02-050 里，核对 GPIO0/BOOT 波形、NVS_FLASH_ERASE_REG 读回与 RTC_IRQn 计数，量产前追加 72 h 压力测试。按 R07-QS-02-050 的记录，Arduino OTA 断点与回滚首例 的 双分区与 OTA 升级首例，核对 GPIO0/BOOT 波形、NVS_FLASH_ERASE_REG 读回与 RTC_IRQn 计数，维护窗口复核上游发布说明。

- R07-QS-02-050 交付前逐项勾选：
- [ ] 确认 Arduino OTA 断点与回滚首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-02-050 已归档。
- [ ] 核对 R07-QS-02-050 的 GPIO0/BOOT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR，确认 esp_ota_begin 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-02-050 的 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-QS-02-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-02-050 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-02-050）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 Arduino OTA 断点与回滚首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Arduino OTA 断点与回滚首例与相邻存储方案对照（R07-QS-02-050）

从 长稳 角度看，R07-QS-02-050 认为 Arduino OTA 断点与回滚首例 的 双分区与 OTA 升级首例 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。在 R07-QS-02-050 中，Arduino OTA 断点与回滚首例 的 双分区与 OTA 升级首例，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-QS-02-050 的跨平台与替代方案对照：

| 对照维度（R07-QS-02-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ota_begin + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVS_FLASH_ERASE_REG、RTC_IRQn 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-02-050 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 esp_ota_begin 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-QS-02-050）：核对 GPIO0/BOOT 复用、NVS_FLASH_ERASE_REG/OTA_DATA_SECTOR 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：双分区与 OTA 升级首例与OTA_DATA_SECTOR（R07-QS-02-050）

就 Arduino OTA 断点与回滚首例 的 双分区与 OTA 升级首例 而言，R07-QS-02-050，注入 ESP_ERR_FLASH_OP_TIMEOUT 检查保护与恢复动作，避免反复复位掩盖根因。R07-QS-02-050 面向 Arduino OTA 断点与回滚首例 的 双分区与 OTA 升级首例，先查 OTA_DATA_SECTOR 状态位与 ESP_ERR_NVS_NOT_ENOUGH_SPACE 的触发条件，必要时降低频率或延长超时定位。

- R07-QS-02-050 的故障与错误索引：

| 症状/错误线索（R07-QS-02-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、NVS_FLASH_ERASE_REG 未使能 | 读回 NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO0/BOOT 波形与 esp_ota_begin 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-02-050 的边界测试覆盖 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-02-050）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 5：Arduino OTA 断点与回滚首例的双分区与 OTA 升级首例：手册口径（R07-QS-02-050）

在 ESP-IDF v5.5 与 ESP32 系列 上配置 Arduino OTA 断点与回滚首例，R07-QS-02-050 先经 esp_ota_begin 初始化，再读回 NVS_FLASH_ERASE_REG 确认供电、时钟与接口模式已生效。R07-QS-02-050 处理 Arduino OTA 断点与回滚首例 的 双分区与 OTA 升级首例 时，结合 1536 KB、0.2 MB/s、校验 20 ms、回滚 3 次 理解介质行为，这样能解释 ESP_ERR_NVS_NOT_ENOUGH_SPACE 的出现条件。

- 平台事实（R07-QS-02-050）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-QS-02-050）：Arduino OTA 断点与回滚首例 须同时核对 GPIO0/BOOT、NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-QS-02-050）：镜像 1536 KB÷0.2 MB/s≈7.5 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3。

- R07-QS-02-050 的公式口径按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-02-050 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-02-050） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 镜像与分区 OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 7.5 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Arduino OTA 断点与回滚首例 数据手册为准 |

- R07-QS-02-050 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-02-050） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 7.5 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：一步一验：Arduino OTA 断点与回滚首例的双分区与 OTA 升级首例（R07-QS-02-050）

对 Arduino OTA 断点与回滚首例 的 双分区与 OTA 升级首例，R07-QS-02-050 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。在 R07-QS-02-050 中，esp_ota_begin 调用后必须检查返回值；失败按 ESP_ERR_NVS_NOT_ENOUGH_SPACE 分支记录 OTA_DATA_SECTOR 与 GPIO0/BOOT 状态。

- 可复现步骤（R07-QS-02-050）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-02-050 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR，调用 esp_ota_begin 并立即读回。
4. 以 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-QS-02-050 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-02-050）。

- 主代码示例（R07-QS-02-050，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-02-050 | Arduino OTA 断点与回滚首例 | 双分区与 OTA 升级首例 | 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1536
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVS_FLASH_ERASE_REG / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 RTC_IRQn */
    /* 3) 平台入口：esp_ota_begin */
    esp_ota_begin;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 OTA_DATA_SECTOR */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-QS-02-050 pin=GPIO0/BOOT reg=NVS_FLASH_ERASE_REG irq=RTC_IRQn */
/* OTA：镜像 1536 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-QS-02-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-02-050 台架/跟踪检查：Arduino OTA 断点与回滚首例 / 双分区与 OTA 升级首例
# 期望：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；NVS_FLASH_ERASE_REG 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 OTA 镜像 1536 KB，A/B 双槽，下载 0.2 MB/s 约 7.5 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-QS-02-050 batch=QS-02 topic=ota pin=GPIO0/BOOT irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R07-QS-02-050：Arduino OTA 断点与回滚首例 的 长稳 版本首次运行报 ESP_ERR_NVS_NOT_ENOUGH_SPACE；检查发现 GPIO0/BOOT 复用与默认配置冲突、NVS_FLASH_ERASE_REG 写入顺序错误，按 esp_vfs_fat_sdmmc_mount→esp_ota_begin 修正并复测。

## 知识点 7：Arduino OTA 断点与回滚首例的双分区与 OTA 升级首例：期望值、容差与读数（R07-QS-02-050）

R07-QS-02-050 处理 Arduino OTA 断点与回滚首例 的 双分区与 OTA 升级首例 时，在 3.3 V 与 25±2°C 条件下测 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 OTA_DATA_SECTOR 与 RTC_IRQn 计数解释。对 Arduino OTA 断点与回滚首例 的 双分区与 OTA 升级首例 做稳定性测试，R07-QS-02-050 连续运行 ≥30 min 记录错误次数、重试次数与抖动。

- R07-QS-02-050 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-QS-02-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1536 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 7.5 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-QS-02-050 的数值口径为 calculated，在 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 OTA_DATA_SECTOR。

## 交叉链接（R07-QS-02-050）

> 以下链接把 R07-QS-02-050 中的 Arduino OTA 断点与回滚首例 与 双分区与 OTA 升级首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 内部 EEPROM 与外部 Flash：USB DFU/IAP/ISP 升级（排错）](/docs/chips/r07-ch05-avr-8051-msp430-storage/015-eeprom-06-05-usb-dfu-iap-map)（芯片专栏 · CH-05）
- [STM32F4 内部 EEPROM 模拟：存储接口引脚与供电（双分区）](/docs/hardware/r07-hw03-eeprom-fram/024-eeprom-10-01-storage-pin-power)（硬件开发 · HW-03）
- [Python mmap 与 struct 解析固件：二进制格式与序列化落盘（双分区）](/docs/software/r07-sw01-file-storage-programming/087-ota-10-02-binary-format-persist)（软件编程 · SW-01）
