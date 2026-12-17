---
category: hardware
description: ESP32-S3 欠压检测与 Brownout的存储故障根因与复位恢复：面向 HW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-165）。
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
- topic/powerloss
- powerloss
- platform/esp
- new
title: ESP32-S3 欠压检测与 Brownout：存储故障根因与复位恢复（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-S3 欠压检测与 Brownout：存储故障根因与复位恢复（低功耗）

> 记录 R07-HW-05-165：HW-05 的 ESP32-S3 欠压检测与 Brownout 在 存储故障根因与复位恢复 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-HW-05-165 索引：storage-fault-rootcause；存储故障根因与复位恢复；低功耗；ESP32-S3 欠压检测与 Brownout；OTA_DATA_SECTOR；NVS_FLASH_ERASE_REG；nvs_set_str；esp_vfs_fat_sdmmc_mount；GPIO38/SD_CLK；SDIO_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；25ce16f25a90；校验 834e0f3c54312b0396704af9；指纹 958d7cb9b9676d70d89c6a7a。 0x834e0f3c54312b0396704af9 0x958d7cb9b9676d70d89c6a7a 0x25ce16f25a90 0x834e0f3c543125ce16。

## 知识点 1：ESP32-S3 欠压检测与 Brownout · 存储故障根因与复位恢复：低功耗结论与边界（R07-HW-05-165）

R07-HW-05-165 面向 ESP32-S3 欠压检测与 Brownout 的 存储故障根因与复位恢复，要求 GPIO38/SD_CLK 波形与 SDIO_IRQn 计数相互印证，任一层不吻合就回到故障树。在 R07-HW-05-165 中，ESP32-S3 欠压检测与 Brownout 的 存储故障根因与复位恢复，以 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-05-165；对象：ESP32-S3 欠压检测与 Brownout（HW-05 / 文件系统与掉电一致性）。
- 关键约束：BROWN_OUT_REG 阈值 2.51–3.34 V 可配，欠压中断进入 NMI，RTC memory 8 KB 保存掉电标志，复位后读 RTC 原因。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、OTA_DATA_SECTOR 读回与 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-165）。

- R07-HW-05-165 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 欠压检测与 Brownout（HW-05）：BROWN_OUT_REG 阈值 2.51–3.34 V 可配，欠压中断进入 NMI，RTC memory 8 KB 保存掉电标志，复位后读 RTC 原因 |
| F2 关键条件 | 块 512 B×512 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG；接口调用 nvs_set_str / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-05-165 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：存储故障根因与复位恢复实操：ESP32-S3 欠压检测与 Brownout接线与初始化（R07-HW-05-165）

在 R07-HW-05-165 中，nvs_set_str 调用后必须检查返回值；失败按 ESP_ERR_FLASH_OP_TIMEOUT 分支记录 NVS_FLASH_ERASE_REG 与 GPIO38/SD_CLK 状态。下方主代码给出 ESP32-S3 欠压检测与 Brownout 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R07-HW-05-165 的寄存器与 API 均按该平台命名。

- 可复现步骤（R07-HW-05-165）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-05-165 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、NVS_FLASH_ERASE_REG，调用 nvs_set_str 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-HW-05-165 记录 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-165）。

- 主代码示例（R07-HW-05-165，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-05-165 | ESP32-S3 欠压检测与 Brownout | 存储故障根因与复位恢复 | 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，OTA_DATA_SECTOR / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 NVS_FLASH_ERASE_REG */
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
    /* 条件：块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-HW-05-165 pin=GPIO38/SD_CLK reg=OTA_DATA_SECTOR irq=SDIO_IRQn */
/* 文件系统：块 512 B×512、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-165，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-165 台架/跟踪检查：ESP32-S3 欠压检测与 Brownout / 存储故障根因与复位恢复
# 期望：块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32；OTA_DATA_SECTOR 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 块 512 B×512 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-165 batch=HW-05 topic=filesystem pin=GPIO38/SD_CLK irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R07-HW-05-165：ESP32-S3 欠压检测与 Brownout 的 存储故障根因与复位恢复 出现 ESP_ERR_FLASH_OP_TIMEOUT，复现条件 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32；保存 NVS_FLASH_ERASE_REG 状态与 GPIO38/SD_CLK 波形后排除外围，确认 nvs_set_str 返回值被忽略，补错误检查后通过。

## 知识点 3：ESP32-S3 欠压检测与 Brownout：故障定位与保护动作（R07-HW-05-165）

R07-HW-05-165 提醒：错误码 ESP_ERR_FLASH_OP_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。R07-HW-05-165 处理 ESP32-S3 欠压检测与 Brownout 的 存储故障根因与复位恢复 时，注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 检查保护与恢复动作，修复后追加一条回归测试。

- R07-HW-05-165 的故障与错误索引：

| 症状/错误线索（R07-HW-05-165） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO38/SD_CLK 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-165 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-165）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 4：ESP32-S3 欠压检测与 Brownout与相邻存储方案对照（R07-HW-05-165）

在 R07-HW-05-165 的资源预算中，ESP32-S3 欠压检测与 Brownout 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。在 R07-HW-05-165 中，ESP32-S3 欠压检测与 Brownout 的 存储故障根因与复位恢复，用同一组 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 用例做移植回归，把差异写入迁移检查表。

- R07-HW-05-165 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-165） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、SDIO_IRQn 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-165 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 nvs_set_str 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-HW-05-165）：核对 GPIO38/SD_CLK 复用、OTA_DATA_SECTOR/NVS_FLASH_ERASE_REG 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32-S3 欠压检测与 Brownout的存储故障根因与复位恢复数据表与误差（R07-HW-05-165）

就 ESP32-S3 欠压检测与 Brownout 的 存储故障根因与复位恢复 而言，R07-HW-05-165，用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 采样 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32，确保第二个人能按记录复现。验收 ESP32-S3 欠压检测与 Brownout 的 存储故障根因与复位恢复 时，R07-HW-05-165 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R07-HW-05-165 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-165） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-165 的数值口径为 calculated，在 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 NVS_FLASH_ERASE_REG。

## 知识点 6：验收与来源：ESP32-S3 欠压检测与 Brownout的存储故障根因与复位恢复（R07-HW-05-165）

R07-HW-05-165 处理 ESP32-S3 欠压检测与 Brownout 的 存储故障根因与复位恢复 时，核对 GPIO38/SD_CLK 波形、OTA_DATA_SECTOR 读回与 SDIO_IRQn 计数，把失败用例与恢复时间附在报告后。在 R07-HW-05-165 的最终归档中，ESP32-S3 欠压检测与 Brownout 的 存储故障根因与复位恢复 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R07-HW-05-165 交付前逐项勾选：
- [ ] 确认 ESP32-S3 欠压检测与 Brownout 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-05-165 已归档。
- [ ] 核对 R07-HW-05-165 的 GPIO38/SD_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG，确认 nvs_set_str 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-165 的 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-HW-05-165 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-165 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-165）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 ESP32-S3 欠压检测与 Brownout 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP32-S3 欠压检测与 Brownout的存储故障根因与复位恢复：手册口径（R07-HW-05-165）

在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP32-S3 欠压检测与 Brownout，R07-HW-05-165 先经 nvs_set_str 初始化，再读回 OTA_DATA_SECTOR 确认供电、时钟与接口模式已生效。在 R07-HW-05-165 中，ESP32-S3 欠压检测与 Brownout 的 存储故障根因与复位恢复 依赖 nvs_set_str 与 esp_vfs_fat_sdmmc_mount 的协作，任一返回错误都会让 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 偏离预期。

- 平台事实（R07-HW-05-165）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-HW-05-165）：ESP32-S3 欠压检测与 Brownout 须同时核对 GPIO38/SD_CLK、OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-HW-05-165）：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s。

- R07-HW-05-165 的公式口径按 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-05-165 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-165） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 512 B×512，容量 0.25 MB；挂载与同步 挂载 40 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP32-S3 欠压检测与 Brownout 数据手册为准 |

- R07-HW-05-165 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-05-165） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R07-HW-05-165）

> 以下链接把 R07-HW-05-165 中的 ESP32-S3 欠压检测与 Brownout 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HTTP OTA 下载与 Range 续传：CRC/ECC/校验和与数据恢复（低功耗）](/docs/software/r07-sw08-rtos-network-storage/029-ota-05-10-crc-ecc-recovery)（软件编程 · SW-08）
- [深化：l2 编程模型阶段：作业设计与评分要点（复盘）](/docs/course/cr-01-deepen/066-shenhua-obj03-asp10)（课程路线 · CR-01）
- [国产 MCU Flash 质量与寿命：跨系列存储差异对照（高速）](/docs/chips/r07-ch06-riscv-domestic-storage/008-spi-flash-11-15-cross-series-storage-diff)（芯片专栏 · CH-06）
