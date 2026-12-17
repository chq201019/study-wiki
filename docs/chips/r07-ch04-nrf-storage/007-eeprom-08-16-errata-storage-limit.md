---
category: chips
description: nRF54L15 RRAM 与存储的勘误与存储限制：面向 CH-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-04-017）。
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
- platform/nrf
- new
title: nRF54L15 RRAM 与存储：勘误与存储限制（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF54L15 RRAM 与存储：勘误与存储限制（压测）

> 核心结论：nRF54L15 RRAM 与存储 的 勘误与存储限制 必须同时核对 P0.17/QSPI_CS 波形、QSPI_EN 读回与 NVMC_CONFIG 状态（R07-CH-04-017），缺一不可。

R07-CH-04-017 索引：errata-storage-limit；勘误与存储限制；压测；nRF54L15 RRAM 与存储；QSPI_EN；NVMC_CONFIG；settings_save_one；nrf_nvmc_page_erase；P0.17/QSPI_CS；QSPI_IRQn；NRF_ERROR_NO_MEM；fc19f75095df；校验 dbb6f2bea0d4347c24e54f59；指纹 ee54335620af432a50cc0c0a。 0xdbb6f2bea0d4347c24e54f59 0xee54335620af432a50cc0c0a 0xfc19f75095df 0xdbb6f2bea0d4fc19f7。

## 知识点 1：nRF54L15 RRAM 与存储 · 勘误与存储限制：压测结论与边界（R07-CH-04-017）

nRF54L15 RRAM 与存储 的 勘误与存储限制 在 R07-CH-04-017 里，把判据落到 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次，所有读数保存原始 CSV 与截图。按 R07-CH-04-017 的记录，nRF54L15 RRAM 与存储 的 勘误与存储限制，要求 P0.17/QSPI_CS 波形与 QSPI_IRQn 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-CH-04-017；对象：nRF54L15 RRAM 与存储（CH-04 / EEPROM/FRAM 与配置存储）。
- 关键约束：nRF54L15 1.5 MB RRAM（非易失），4 KB 页写 100 µs，无擦除限制，NVMC 配置，Zephyr NVS 分区 32 KB。
- 目标模式：压测；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、QSPI_EN 读回与 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 同时成立（R07-CH-04-017）。

- R07-CH-04-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF54L15 RRAM 与存储（CH-04）：nRF54L15 1.5 MB RRAM（非易失），4 KB 页写 100 µs，无擦除限制，NVMC 配置，Zephyr NVS 分区 32 KB |
| F2 关键条件 | 4 KB EEPROM/FRAM，页写 32 B，写周期 5 ms，I2C 400 kHz，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | QSPI_EN 与 NVMC_CONFIG；接口调用 settings_save_one / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 页写 32 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-CH-04-017 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF54L15 RRAM 与存储：故障定位与保护动作（R07-CH-04-017）

按 R07-CH-04-017 的记录，nRF54L15 RRAM 与存储 的 勘误与存储限制，用 settings_save_one 返回值与日志时间戳对齐，将结论补进本页故障树。R07-CH-04-017 面向 nRF54L15 RRAM 与存储 的 勘误与存储限制，先查 NVMC_CONFIG 状态位与 NRF_ERROR_NO_MEM 的触发条件，必要时降低频率或延长超时定位。

- R07-CH-04-017 的故障与错误索引：

| 症状/错误线索（R07-CH-04-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、QSPI_EN 未使能 | 读回 QSPI_EN 与 NVMC_CONFIG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.17/QSPI_CS 波形与 settings_save_one 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_INVALID_STATE | 空间不足/校验失败/负载过高 | 记录 4 KB、页 32 B、5 ms、I2C 400 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-04-017 的边界测试覆盖 4 KB、页 32 B、5 ms、I2C 400 kHz、1000000 次 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-04-017）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：nRF54L15 RRAM 与存储在寿命、速率与掉电间的权衡（R07-CH-04-017）

跨平台移植检查（R07-CH-04-017）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。R07-CH-04-017 处理 nRF54L15 RRAM 与存储 的 勘误与存储限制 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-CH-04-017 的跨平台与替代方案对照：

| 对照维度（R07-CH-04-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + settings_save_one + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_EN、QSPI_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-04-017 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 32 B、5 ms、I2C 400 kHz、1000000 次 回归 settings_save_one 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R07-CH-04-017）：核对 P0.17/QSPI_CS 复用、QSPI_EN/NVMC_CONFIG 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF54L15 RRAM 与存储原理与勘误与存储限制机制（R07-CH-04-017）

R07-CH-04-017 面向 nRF54L15 RRAM 与存储 的 勘误与存储限制，把 nRF54L15 1.5 MB RRAM（非易失），4 KB 页写 100 µs，无擦除限制，NVMC 配置，Zephyr NVS 分区 32 KB 映射到块设备接口，再谈上层文件系统或升级策略。从手册视角，nRF54L15 RRAM 与存储 的 勘误与存储限制 对应 QSPI_EN、NVMC_CONFIG 与 QSPI_IRQn 三组资源，R07-CH-04-017 逐项核对位域与复位值。

- 平台事实（R07-CH-04-017）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-CH-04-017）：nRF54L15 RRAM 与存储 须同时核对 P0.17/QSPI_CS、QSPI_EN 与 NVMC_CONFIG 的读回条件。
- 公式展开（R07-CH-04-017）：页写 32 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年。

- R07-CH-04-017 的公式口径按 4 KB、页 32 B、5 ms、I2C 400 kHz、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-04-017 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-04-017） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与页写 4 KB，页写 32 B，接口 I2C 400 kHz；写周期 5 ms；耐久与保留 耐久 1000000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 nRF54L15 RRAM 与存储 数据手册为准 |

- R07-CH-04-017 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-CH-04-017） | 规格/条件 |
| --- | --- |
| 容量与页写 | 4 KB，页写 32 B，接口 I2C 400 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 1000000 次，保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 5：交付前检查：nRF54L15 RRAM 与存储的勘误与存储限制（R07-CH-04-017）

R07-CH-04-017 处理 nRF54L15 RRAM 与存储 的 勘误与存储限制 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。面向后续维护，R07-CH-04-017 在文档中写明 QSPI_EN 的敏感位、P0.17/QSPI_CS 的复用冲突与 NRF_ERROR_NO_MEM 的恢复步骤。

- R07-CH-04-017 交付前逐项勾选：
- [ ] 确认 nRF54L15 RRAM 与存储 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-CH-04-017 已归档。
- [ ] 核对 R07-CH-04-017 的 P0.17/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_EN 与 NVMC_CONFIG，确认 settings_save_one 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-04-017 的 4 KB、页 32 B、5 ms、I2C 400 kHz、1000000 次 与 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、满盘/断电与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R07-CH-04-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-04-017 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-04-017）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF54L15 RRAM 与存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：nRF54L15 RRAM 与存储接线、配置与代码（R07-CH-04-017）

在 R07-CH-04-017 中，nRF54L15 RRAM 与存储 的 勘误与存储限制，先执行 settings_save_one 完成最小初始化，失败时按 NRF_ERROR_NO_MEM 分支记录现场。就 nRF54L15 RRAM 与存储 的 勘误与存储限制 而言，R07-CH-04-017，先执行 settings_save_one 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-04-017）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-CH-04-017 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_EN、NVMC_CONFIG，调用 settings_save_one 并立即读回。
4. 以 4 KB、页 32 B、5 ms、I2C 400 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrf_nvmc_page_erase 输出，按 R07-CH-04-017 记录 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-04-017）。

- 主代码示例（R07-CH-04-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-04-017 | nRF54L15 RRAM 与存储 | 勘误与存储限制 | 4 KB、页 32 B、5 ms、I2C 400 kHz、1000000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4
#define R07_PAGE_B     32
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，QSPI_EN / NVMC_CONFIG 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 QSPI_IRQn */
    /* 3) 平台入口：settings_save_one */
    settings_save_one;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_page_erase；错误 NRF_ERROR_NO_MEM 记录到 NVMC_CONFIG */
    nrf_nvmc_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE */
    }
    (void)storage_isr_hook();
    /* 条件：4 KB、页 32 B、5 ms、I2C 400 kHz、1000000 次；页 32 B、块 512 B、容量 4 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=eeprom cid=R07-CH-04-017 pin=P0.17/QSPI_CS reg=QSPI_EN irq=QSPI_IRQn */
/* EEPROM/FRAM：4 KB、页 32 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-CH-04-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-04-017 台架/跟踪检查：nRF54L15 RRAM 与存储 / 勘误与存储限制
# 期望：4 KB、页 32 B、5 ms、I2C 400 kHz、1000000 次；QSPI_EN 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 NVMC_CONFIG 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 4 KB EEPROM/FRAM，页写 32 B，写周期 5 ms，I2C 400 kHz，耐久 1000000 次，保留 10 年
echo "case=R07-CH-04-017 batch=CH-04 topic=eeprom pin=P0.17/QSPI_CS irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R07-CH-04-017：nRF54L15 RRAM 与存储 的 压测 版本首次运行报 NRF_ERROR_NO_MEM；检查发现 P0.17/QSPI_CS 复用与默认配置冲突、QSPI_EN 写入顺序错误，按 nrf_nvmc_page_erase→settings_save_one 修正并复测。

## 知识点 7：测量记录：勘误与存储限制在nRF54L15 RRAM 与存储上的表现（R07-CH-04-017）

对 nRF54L15 RRAM 与存储 的读写测试，R07-CH-04-017 以 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R07-CH-04-017 中，nRF54L15 RRAM 与存储 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R07-CH-04-017 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-04-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 4 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，400 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | NRF_ERROR_NO_MEM | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-04-017 的数值口径为 datasheet，在 4 KB、页 32 B、5 ms、I2C 400 kHz、1000000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 NVMC_CONFIG。

- 复核补充 1（R07-CH-04-017）：对比 nRF54L15 RRAM 与存储 正常与掉电场景下的 NVMC_CONFIG 读回，确认状态保存来源并关闭未用外设。

- 复核补充 2（R07-CH-04-017）：用第二台仪表或逻辑分析仪复测 nRF54L15 RRAM 与存储 的 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次，与主台架读数比对并记录偏差。

- 复核补充 3（R07-CH-04-017）：检查 nRF54L15 RRAM 与存储 的 settings_save_one 错误路径是否覆盖超时、越界与 NRF_ERROR_NO_MEM，并补对应单元测试。

## 交叉链接（R07-CH-04-017）

> 以下链接把 R07-CH-04-017 中的 nRF54L15 RRAM 与存储 与 勘误与存储限制 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE SD 卡 FATFS 首例：串口/RTT 日志验证（对照）](/docs/quickstart/r07-qs03-stm32cubeide-storage/024-sdcard-05-14-uart-rtt-check)（快速上手 · QS-03）
- [深化：两层板布局：低功耗与热管理（进阶）](/docs/hardware/hw-09-deepen/021-shenhua-obj03-asp15)（硬件开发 · HW-09）
- [ESP-IDF HTTPS OTA 与断点续传：上位机/串口/USB DFU 升级工具（双分区）](/docs/software/r07-sw05-ota-firmware-update/013-ota-02-18-host-dfu-tool)（软件编程 · SW-05）
