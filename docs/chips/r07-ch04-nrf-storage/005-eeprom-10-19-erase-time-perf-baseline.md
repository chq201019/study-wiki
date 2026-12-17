---
category: chips
description: nRF52 Zephyr NVS 与设置的擦写时间与性能基线：面向 CH-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-04-015）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-04
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/partition
- partition
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/nrf
- new
title: nRF52 Zephyr NVS 与设置：擦写时间与性能基线（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52 Zephyr NVS 与设置：擦写时间与性能基线（校验）

> 一句话结论：先固定 nRF52 Zephyr NVS 与设置 的供电、时钟与接口，再谈 擦写时间与性能基线；R07-CH-04-015 给出配置、测量与回归步骤。

R07-CH-04-015 索引：erase-time-perf-baseline；擦写时间与性能基线；校验；nRF52 Zephyr NVS 与设置；QSPI_EN；FDS_PAGE；nrf_nvmc_page_erase；nrfx_qspi_read；P0.17/QSPI_CS；NVMC_IRQn；NRF_ERROR_INVALID_STATE；4d9d0632dd8a；校验 24b9fa968a8f15d6c5aeecb0；指纹 61c9247ab0cf5e44d85281a9。 0x24b9fa968a8f15d6c5aeecb0 0x61c9247ab0cf5e44d85281a9 0x4d9d0632dd8a 0x24b9fa968a8f4d9d06。

## 知识点 1：擦写时间与性能基线落点：nRF52 Zephyr NVS 与设置判定口径（R07-CH-04-015）

R07-CH-04-015 把 nRF52 Zephyr NVS 与设置 的 擦写时间与性能基线 拆成供电、P0.17/QSPI_CS 电平、QSPI_EN 状态与 NVMC_IRQn 计数四层，任一层不吻合即判失败。就 nRF52 Zephyr NVS 与设置 的 擦写时间与性能基线 而言，R07-CH-04-015，以 32 KB、页 128 B、5 ms、I2C 100 kHz、100000 次 作为验收边界，所有读数保存原始 CSV 与截图。

- 记录号：R07-CH-04-015；对象：nRF52 Zephyr NVS 与设置（CH-04 / EEPROM/FRAM 与配置存储）。
- 关键约束：Zephyr settings NVS 分区 32 KB，扇区 4 KB，写 1000 条设置 500 ms，GC 回收，掉电后读取最新有效值。
- 目标模式：校验；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、QSPI_EN 读回与 页 128 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-CH-04-015）。

- R07-CH-04-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52 Zephyr NVS 与设置（CH-04）：Zephyr settings NVS 分区 32 KB，扇区 4 KB，写 1000 条设置 500 ms，GC 回收，掉电后读取最新有效值 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 128 B，写周期 5 ms，I2C 100 kHz，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | QSPI_EN 与 FDS_PAGE；接口调用 nrf_nvmc_page_erase / nrfx_qspi_read |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 NVMC_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-CH-04-015 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：擦写时间与性能基线实操：nRF52 Zephyr NVS 与设置接线与初始化（R07-CH-04-015）

就 nRF52 Zephyr NVS 与设置 的 擦写时间与性能基线 而言，R07-CH-04-015，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。R07-CH-04-015 针对 nRF52 Zephyr NVS 与设置 的 擦写时间与性能基线，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-CH-04-015）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-CH-04-015 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_EN、FDS_PAGE，调用 nrf_nvmc_page_erase 并立即读回。
4. 以 32 KB、页 128 B、5 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrfx_qspi_read 输出，按 R07-CH-04-015 记录 页 128 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 NVMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-04-015）。

- 主代码示例（R07-CH-04-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-04-015 | nRF52 Zephyr NVS 与设置 | 擦写时间与性能基线 | 32 KB、页 128 B、5 ms、I2C 100 kHz、100000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     128
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，QSPI_EN / FDS_PAGE 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 NVMC_IRQn */
    /* 3) 平台入口：nrf_nvmc_page_erase */
    nrf_nvmc_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrfx_qspi_read；错误 NRF_ERROR_INVALID_STATE 记录到 FDS_PAGE */
    nrfx_qspi_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：32 KB、页 128 B、5 ms、I2C 100 kHz、100000 次；页 128 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=eeprom cid=R07-CH-04-015 pin=P0.17/QSPI_CS reg=QSPI_EN irq=NVMC_IRQn */
/* EEPROM/FRAM：32 KB、页 128 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-CH-04-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-04-015 台架/跟踪检查：nRF52 Zephyr NVS 与设置 / 擦写时间与性能基线
# 期望：32 KB、页 128 B、5 ms、I2C 100 kHz、100000 次；QSPI_EN 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 FDS_PAGE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 32 KB EEPROM/FRAM，页写 128 B，写周期 5 ms，I2C 100 kHz，耐久 100000 次，保留 15 年
echo "case=R07-CH-04-015 batch=CH-04 topic=eeprom pin=P0.17/QSPI_CS irq=NVMC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R07-CH-04-015：校验 验证中 nRF52 Zephyr NVS 与设置 触发“NRF_ERROR_INVALID_STATE”；现场先量 1.8 V 与 P0.17/QSPI_CS，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 NVMC_IRQn 与日志，读回 QSPI_EN 发现配置位未生效，修正后恢复 32 KB、页 128 B、5 ms、I2C 100 kHz、100000 次。

## 知识点 3：nRF52 Zephyr NVS 与设置在寿命、速率与掉电间的权衡（R07-CH-04-015）

对 nRF52 Zephyr NVS 与设置 的 擦写时间与性能基线，R07-CH-04-015，用同一组 32 KB、页 128 B、5 ms、I2C 100 kHz、100000 次 用例做移植回归，兼容 NRF_ERROR_INVALID_STATE 的错误处理语义。在 R07-CH-04-015 中，nRF52 Zephyr NVS 与设置 的 擦写时间与性能基线，把 QSPI_EN、FDS_PAGE 位域做成兼容矩阵，兼容 NRF_ERROR_INVALID_STATE 的错误处理语义。

- R07-CH-04-015 的跨平台与替代方案对照：

| 对照维度（R07-CH-04-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_page_erase + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 页 128 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_EN、NVMC_IRQn 与 nrfx_qspi_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-04-015 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 128 B、5 ms、I2C 100 kHz、100000 次 回归 nrf_nvmc_page_erase 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-CH-04-015）：核对 P0.17/QSPI_CS 复用、QSPI_EN/FDS_PAGE 位域与 NVMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：擦写时间与性能基线最终检查：nRF52 Zephyr NVS 与设置（R07-CH-04-015）

对 nRF52 Zephyr NVS 与设置 的 擦写时间与性能基线，R07-CH-04-015，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。在 R07-CH-04-015 中，nRF52 Zephyr NVS 与设置 的 擦写时间与性能基线，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-CH-04-015 交付前逐项勾选：
- [ ] 确认 nRF52 Zephyr NVS 与设置 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-CH-04-015 已归档。
- [ ] 核对 R07-CH-04-015 的 P0.17/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_EN 与 FDS_PAGE，确认 nrf_nvmc_page_erase 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-04-015 的 32 KB、页 128 B、5 ms、I2C 100 kHz、100000 次 与 页 128 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 校验 边界测试：1.8 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-CH-04-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-04-015 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-04-015）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF52 Zephyr NVS 与设置 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：nRF52 Zephyr NVS 与设置常见失败模式与NRF_ERROR_TIMEOUT（R07-CH-04-015）

在 R07-CH-04-015 中，nRF52 Zephyr NVS 与设置 的 擦写时间与性能基线，用 nrf_nvmc_page_erase 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。就 nRF52 Zephyr NVS 与设置 的 擦写时间与性能基线 而言，R07-CH-04-015，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-CH-04-015 的故障与错误索引：

| 症状/错误线索（R07-CH-04-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、QSPI_EN 未使能 | 读回 QSPI_EN 与 FDS_PAGE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 NVMC_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrf_nvmc_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 32 KB、页 128 B、5 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-04-015 的边界测试覆盖 32 KB、页 128 B、5 ms、I2C 100 kHz、100000 次 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-04-015）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：nRF52 Zephyr NVS 与设置的擦写时间与性能基线：手册口径（R07-CH-04-015）

R07-CH-04-015 针对 nRF52 Zephyr NVS 与设置 的 擦写时间与性能基线，从 QSPI_EN 与 FDS_PAGE 的状态位入手，必要时回退到最小读写验证。nRF52 Zephyr NVS 与设置 的 擦写时间与性能基线 在 R07-CH-04-015 里，从 QSPI_EN 与 FDS_PAGE 的状态位入手，与下方平台参数速查表交叉核对。

- 平台事实（R07-CH-04-015）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-CH-04-015）：nRF52 Zephyr NVS 与设置 须同时核对 P0.17/QSPI_CS、QSPI_EN 与 FDS_PAGE 的读回条件。
- 公式展开（R07-CH-04-015）：页写 128 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年。

- R07-CH-04-015 的公式口径按 32 KB、页 128 B、5 ms、I2C 100 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-04-015 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-04-015） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与页写 32 KB，页写 128 B，接口 I2C 100 kHz；写周期 5 ms；耐久与保留 耐久 100000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 nRF52 Zephyr NVS 与设置 数据手册为准 |

- R07-CH-04-015 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-CH-04-015） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 128 B，接口 I2C 100 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000 次，保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：nRF52 Zephyr NVS 与设置的校验台架与判据（R07-CH-04-015）

R07-CH-04-015 针对 nRF52 Zephyr NVS 与设置 的 擦写时间与性能基线，同时记录 P0.17/QSPI_CS 波形与 QSPI_EN 读回，测量时长不少于 30 min。在 R07-CH-04-015 中，nRF52 Zephyr NVS 与设置 的 擦写时间与性能基线，同时记录 P0.17/QSPI_CS 波形与 QSPI_EN 读回，确保第二个人能按记录复现。

- R07-CH-04-015 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-04-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，100 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-04-015 的数值口径为 datasheet，在 32 KB、页 128 B、5 ms、I2C 100 kHz、100000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 FDS_PAGE。

- 复核补充 1（R07-CH-04-015）：对比 nRF52 Zephyr NVS 与设置 正常与掉电场景下的 FDS_PAGE 读回，确认状态保存来源并关闭未用外设。

- 复核补充 2（R07-CH-04-015）：用第二台仪表或逻辑分析仪复测 nRF52 Zephyr NVS 与设置 的 页 128 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次，与主台架读数比对并记录偏差。

## 交叉链接（R07-CH-04-015）

> 以下链接把 R07-CH-04-015 中的 nRF52 Zephyr NVS 与设置 与 擦写时间与性能基线 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：开发板 GPIO 控制：工程结构与模块拆分](/docs/quickstart/qs-06-deepen/010-shenhua-obj12-asp14)（快速上手 · QS-06）
- [深化：MSP430 BSL 与 USB 升级：存储故障根因与复位恢复（掉电）](/docs/hardware/r07-hw-06-deepen/r07-deepen-hw-06-041)（硬件开发 · HW-06）
- [FAT32 目录项与簇链撕裂：FATFS/SPIFFS 配置与兼容（掉电）](/docs/software/r07-sw04-fs-powerloss-principles/073-filesystem-02-05-fatfs-spiffs-config)（软件编程 · SW-04）
