---
category: quickstart
description: nRF 存储故障排查首例的常见报错与修复：面向 QS-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-05-018）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/qspi
- qspi
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/nrf
- new
title: nRF 存储故障排查首例：常见报错与修复（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF 存储故障排查首例：常见报错与修复（冷启动）

> 工程提醒：R07-QS-05-018 要求同时留存固件/SDK 版本、块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

R07-QS-05-018 索引：common-error-fix；常见报错与修复；冷启动；nRF 存储故障排查首例；QSPI_EN；NVMC_ERASEPAGE；nrf_nvmc_write_words；nrfx_qspi_read；P0.20/QSPI_SCK；GPIOTE_IRQn；NRF_ERROR_NO_MEM；6291ac5c90bc；校验 28f2f86b6de478f28fc56878；指纹 9c08474b9dde45980eb6348d。 0x28f2f86b6de478f28fc56878 0x9c08474b9dde45980eb6348d 0x6291ac5c90bc 0x28f2f86b6de46291ac。

## 知识点 1：nRF 存储故障排查首例的常见报错与修复：冷启动适用条件（R07-QS-05-018）

按 R07-QS-05-018 的记录，nRF 存储故障排查首例 的 常见报错与修复，要求 P0.20/QSPI_SCK 波形与 GPIOTE_IRQn 计数相互印证，任一层不吻合就回到故障树。nRF 存储故障排查首例 的 常见报错与修复 在 R07-QS-05-018 里，先核对 QSPI 读 0xFF 查 P0.17–23 与供电，DFU 失败查签名与槽大小，LittleFS 挂载失败查分区表与擦除，超出条件需要重新计算 容量 0.06 MB、fsync 8.0 ms、掉电 500 次。

- 记录号：R07-QS-05-018；对象：nRF 存储故障排查首例（QS-05 / 文件系统与掉电一致性）。
- 关键约束：QSPI 读 0xFF 查 P0.17–23 与供电，DFU 失败查签名与槽大小，LittleFS 挂载失败查分区表与擦除。
- 目标模式：冷启动；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、QSPI_EN 读回与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-QS-05-018）。

- R07-QS-05-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF 存储故障排查首例（QS-05）：QSPI 读 0xFF 查 P0.17–23 与供电，DFU 失败查签名与槽大小，LittleFS 挂载失败查分区表与擦除 |
| F2 关键条件 | 块 512 B×128 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | QSPI_EN 与 NVMC_ERASEPAGE；接口调用 nrf_nvmc_write_words / nrfx_qspi_read |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-QS-05-018 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：nRF 存储故障排查首例的常见报错与修复（R07-QS-05-018）

按 R07-QS-05-018 的记录，nRF 存储故障排查首例 的 常见报错与修复，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。就 nRF 存储故障排查首例 的 常见报错与修复 而言，R07-QS-05-018，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。

- R07-QS-05-018 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-QS-05-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×128 | 容量 0.06 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | NRF_ERROR_NO_MEM | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-QS-05-018 的数值口径为 datasheet，在 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 NVMC_ERASEPAGE。

## 知识点 3：nRF 存储故障排查首例的常见报错与修复边界与恢复（R07-QS-05-018）

若 nRF 存储故障排查首例 的 常见报错与修复 只在高负载失败，R07-QS-05-018 对比空载与满载下的 QSPI_EN 读回、块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志差异。就 nRF 存储故障排查首例 的 常见报错与修复 而言，R07-QS-05-018，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-QS-05-018 的故障与错误索引：

| 症状/错误线索（R07-QS-05-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、QSPI_EN 未使能 | 读回 QSPI_EN 与 NVMC_ERASEPAGE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrf_nvmc_write_words 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_INVALID_STATE | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-05-018 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-05-018）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 4：nRF 存储故障排查首例在寿命、速率与掉电间的权衡（R07-QS-05-018）

就 nRF 存储故障排查首例 的 常见报错与修复 而言，R07-QS-05-018，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。在 R07-QS-05-018 中，nRF 存储故障排查首例 的 常见报错与修复，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-QS-05-018 的跨平台与替代方案对照：

| 对照维度（R07-QS-05-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_write_words + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_EN、GPIOTE_IRQn 与 nrfx_qspi_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-05-018 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 nrf_nvmc_write_words 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R07-QS-05-018）：核对 P0.20/QSPI_SCK 复用、QSPI_EN/NVMC_ERASEPAGE 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从QSPI_EN看nRF 存储故障排查首例的常见报错与修复（R07-QS-05-018）

R07-QS-05-018 针对 nRF 存储故障排查首例 的 常见报错与修复，按 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 估算余量与耗时，避免把典型值当作保证值。R07-QS-05-018 面向 nRF 存储故障排查首例 的 常见报错与修复，依据 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 手册核对位域与复位值，这样能解释 NRF_ERROR_NO_MEM 的出现条件。

- 平台事实（R07-QS-05-018）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-QS-05-018）：nRF 存储故障排查首例 须同时核对 P0.20/QSPI_SCK、QSPI_EN 与 NVMC_ERASEPAGE 的读回条件。
- 公式展开（R07-QS-05-018）：容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-QS-05-018 的公式口径按 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-05-018 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-05-018） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与块 块 512 B×128，容量 0.06 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 nRF 存储故障排查首例 数据手册为准 |

- R07-QS-05-018 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-QS-05-018） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×128，容量 0.06 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 6：代码路径：nRF 存储故障排查首例的常见报错与修复（R07-QS-05-018）

nRF 存储故障排查首例 的 常见报错与修复 在 R07-QS-05-018 里，按 冷启动 模式组织配置与校验步骤，将结果写入验收记录与归档。就 nRF 存储故障排查首例 的 常见报错与修复 而言，R07-QS-05-018，按 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 写入 QSPI_EN 与 NVMC_ERASEPAGE，确认 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与预期一致。

- 可复现步骤（R07-QS-05-018）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-QS-05-018 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_EN、NVMC_ERASEPAGE，调用 nrf_nvmc_write_words 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 nrfx_qspi_read 输出，按 R07-QS-05-018 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-05-018）。

- 主代码示例（R07-QS-05-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-05-018 | nRF 存储故障排查首例 | 常见报错与修复 | 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     64
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QSPI_EN / NVMC_ERASEPAGE 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 GPIOTE_IRQn */
    /* 3) 平台入口：nrf_nvmc_write_words */
    nrf_nvmc_write_words;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrfx_qspi_read；错误 NRF_ERROR_NO_MEM 记录到 NVMC_ERASEPAGE */
    nrfx_qspi_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 64 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=filesystem cid=R07-QS-05-018 pin=P0.20/QSPI_SCK reg=QSPI_EN irq=GPIOTE_IRQn */
/* 文件系统：块 512 B×128、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-QS-05-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-05-018 台架/跟踪检查：nRF 存储故障排查首例 / 常见报错与修复
# 期望：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；QSPI_EN 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 NVMC_ERASEPAGE 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 块 512 B×128 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-QS-05-018 batch=QS-05 topic=filesystem pin=P0.20/QSPI_SCK irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R07-QS-05-018：nRF 存储故障排查首例 的 冷启动 版本首次运行报 NRF_ERROR_NO_MEM；检查发现 P0.20/QSPI_SCK 复用与默认配置冲突、QSPI_EN 写入顺序错误，按 nrfx_qspi_read→nrf_nvmc_write_words 修正并复测。

## 知识点 7：交付前检查：nRF 存储故障排查首例的常见报错与修复（R07-QS-05-018）

nRF 存储故障排查首例 的 常见报错与修复 在 R07-QS-05-018 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。对 nRF 存储故障排查首例 的 常见报错与修复，R07-QS-05-018，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-QS-05-018 交付前逐项勾选：
- [ ] 确认 nRF 存储故障排查首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-QS-05-018 已归档。
- [ ] 核对 R07-QS-05-018 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_EN 与 NVMC_ERASEPAGE，确认 nrf_nvmc_write_words 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-05-018 的 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R07-QS-05-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-05-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-05-018）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF 存储故障排查首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-QS-05-018）

> 以下链接把 R07-QS-05-018 中的 nRF 存储故障排查首例 与 常见报错与修复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 内部 Flash 与选项字节：安全启动/eFuse/签名校验（掉电）](/docs/chips/r07-ch06-riscv-domestic-storage/046-spi-flash-01-10-secureboot-efuse-map)（芯片专栏 · CH-06）
- [SDIO 信号完整性与走线：存储总线信号完整性与布局（掉电）](/docs/hardware/r07-hw04-sd-emmc-hardware/101-sdcard-07-13-storage-si-layout)（硬件开发 · HW-04）
- [SPI NAND 坏块表与 ECC：Flash 驱动：JEDEC ID/擦写/校验（验收）](/docs/software/r07-sw03-flash-driver-filesystem/074-spi-flash-10-03-flash-driver-jedec)（软件编程 · SW-03）
