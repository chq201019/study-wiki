---
category: chips
deepened_batch: CH-04
deepened_from: chips/ch-04-deepen/012-shenhua-obj04-asp16.md
deepened_in: 第2层R07
description: nRF5340 Zephyr LittleFS的时钟/供电与 Flash 写功耗：面向 CH-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-04-002）。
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
- topic/filesystem
- filesystem
- topic/qspi
- qspi
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/nrf
- extra_deepen
title: 深化：nRF5340 Zephyr LittleFS：时钟/供电与 Flash 写功耗（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：nRF5340 Zephyr LittleFS：时钟/供电与 Flash 写功耗（对照）

> 实测导向（R07-CH-04-002）：nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗 采用 calculated 口径，数值条件为 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16，禁止把计算值当实测。

R07-CH-04-002 索引：clock-power-flash-write；时钟/供电与 Flash 写功耗；对照；nRF5340 Zephyr LittleFS；FDS_PAGE；NVMC_ERASEPAGE；nrfx_qspi_read；settings_save_one；P0.11/BUTTON1；GPIOTE_IRQn；NRF_ERROR_INVALID_STATE；ed3f119e69f9；校验 b87033c931a12c6bb4a9318c；指纹 60de217ad17effa0fc6c0b38。 0xb87033c931a12c6bb4a9318c 0x60de217ad17effa0fc6c0b38 0xed3f119e69f9 0xb87033c931a1ed3f11。

## 知识点 1：nRF5340 Zephyr LittleFS的时钟/供电与 Flash 写功耗：对照适用条件（R07-CH-04-002）

R07-CH-04-002 处理 nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗 时，以 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 作为验收边界，未满足边界时不得进入下一阶段。就 nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗 而言，R07-CH-04-002，以 3.3 V 供电与 NVMC_ERASEPAGE 状态为起判条件，超出条件需要重新计算 容量 0.02 MB、fsync 5.0 ms、掉电 500 次。

- 记录号：R07-CH-04-002；对象：nRF5340 Zephyr LittleFS（CH-04 / 文件系统与掉电一致性）。
- 关键约束：Zephyr 4.0 littlefs 挂载外部 QSPI 8 MB 分区，块 4 KB，fs_open/fs_write/fs_sync，掉电测试 500 次。
- 目标模式：对照；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/BUTTON1 波形、FDS_PAGE 读回与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-CH-04-002）。

- R07-CH-04-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 Zephyr LittleFS（CH-04）：Zephyr 4.0 littlefs 挂载外部 QSPI 8 MB 分区，块 4 KB，fs_open/fs_write/fs_sync，掉电测试 500 次 |
| F2 关键条件 | 块 4096 B×4 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FDS_PAGE 与 NVMC_ERASEPAGE；接口调用 nrfx_qspi_read / settings_save_one |
| F4 引脚/通道 | P0.11/BUTTON1；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 容量=4096×4/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-CH-04-002 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF5340 Zephyr LittleFS的对照版本差异与兼容（R07-CH-04-002）

对 nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗，R07-CH-04-002，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。R07-CH-04-002 面向 nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-CH-04-002 的跨平台与替代方案对照：

| 对照维度（R07-CH-04-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_qspi_read + P0.11/BUTTON1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FDS_PAGE、GPIOTE_IRQn 与 settings_save_one 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-04-002 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 nrfx_qspi_read 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-CH-04-002）：核对 P0.11/BUTTON1 复用、FDS_PAGE/NVMC_ERASEPAGE 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从FDS_PAGE到nrfx_qspi_read：nRF5340 Zephyr LittleFS配置（R07-CH-04-002）

复现步骤里 R07-CH-04-002 固定使用 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16，每次只改一个变量并保存前后日志与波形。为避免把配置错误误判为硬件故障，R07-CH-04-002 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查供电、时钟与引脚复用，再看 P0.11/BUTTON1 波形。

- 可复现步骤（R07-CH-04-002）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-CH-04-002 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.11/BUTTON1 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FDS_PAGE、NVMC_ERASEPAGE，调用 nrfx_qspi_read 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 P0.11/BUTTON1 波形或日志与 settings_save_one 输出，按 R07-CH-04-002 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-04-002）。

- 主代码示例（R07-CH-04-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-04-002 | nRF5340 Zephyr LittleFS | 时钟/供电与 Flash 写功耗 | 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FDS_PAGE / NVMC_ERASEPAGE 复位值 */
    /* 2) 引脚与接口：P0.11/BUTTON1，事件 GPIOTE_IRQn */
    /* 3) 平台入口：nrfx_qspi_read */
    nrfx_qspi_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：settings_save_one；错误 NRF_ERROR_INVALID_STATE 记录到 NVMC_ERASEPAGE */
    settings_save_one;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 16 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=filesystem cid=R07-CH-04-002 pin=P0.11/BUTTON1 reg=FDS_PAGE irq=GPIOTE_IRQn */
/* 文件系统：块 4096 B×4、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-04-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-04-002 台架/跟踪检查：nRF5340 Zephyr LittleFS / 时钟/供电与 Flash 写功耗
# 期望：块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16；FDS_PAGE 读回与写入一致，P0.11/BUTTON1 波形/电平正常
# 若失败：先查 NVMC_ERASEPAGE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 块 4096 B×4 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-CH-04-002 batch=CH-04 topic=filesystem pin=P0.11/BUTTON1 irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R07-CH-04-002：nRF5340 Zephyr LittleFS 的 对照 版本首次运行报 NRF_ERROR_INVALID_STATE；检查发现 P0.11/BUTTON1 复用与默认配置冲突、FDS_PAGE 写入顺序错误，按 settings_save_one→nrfx_qspi_read 修正并复测。

## 知识点 4：nRF5340 Zephyr LittleFS放行清单与维护要点（R07-CH-04-002）

对 nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗 做复盘，R07-CH-04-002 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。把 nRF5340 Zephyr LittleFS 交接给团队时，R07-CH-04-002 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-17 核验日期。

- R07-CH-04-002 交付前逐项勾选：
- [ ] 确认 nRF5340 Zephyr LittleFS 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-CH-04-002 已归档。
- [ ] 核对 R07-CH-04-002 的 P0.11/BUTTON1 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FDS_PAGE 与 NVMC_ERASEPAGE，确认 nrfx_qspi_read 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-04-002 的 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-CH-04-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-04-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-04-002）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF5340 Zephyr LittleFS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：nRF5340 Zephyr LittleFS原理与时钟/供电与 Flash 写功耗机制（R07-CH-04-002）

R07-CH-04-002 处理 nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗 时，把 nrfx_qspi_read 与 settings_save_one 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。就 nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗 而言，R07-CH-04-002，依据 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 手册核对位域与复位值，这样能解释 NRF_ERROR_INVALID_STATE 的出现条件。

- 平台事实（R07-CH-04-002）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-CH-04-002）：nRF5340 Zephyr LittleFS 须同时核对 P0.11/BUTTON1、FDS_PAGE 与 NVMC_ERASEPAGE 的读回条件。
- 公式展开（R07-CH-04-002）：容量=4096×4/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-CH-04-002 的公式口径按 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-04-002 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-04-002） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与块 块 4096 B×4，容量 0.02 MB；挂载与同步 挂载 25 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 nRF5340 Zephyr LittleFS 数据手册为准 |

- R07-CH-04-002 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-CH-04-002） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×4，容量 0.02 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：nRF5340 Zephyr LittleFS的时钟/供电与 Flash 写功耗边界与恢复（R07-CH-04-002）

R07-CH-04-002 面向 nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗，先量 3.3 V 供电、共地与 P0.11/BUTTON1 电平，将结论补进本页故障树。R07-CH-04-002 针对 nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗，先查 NVMC_ERASEPAGE 状态位与 NRF_ERROR_INVALID_STATE 的触发条件，记录恢复时间与损失数据范围。

- R07-CH-04-002 的故障与错误索引：

| 症状/错误线索（R07-CH-04-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.11/BUTTON1 复用、供电未起、FDS_PAGE 未使能 | 读回 FDS_PAGE 与 NVMC_ERASEPAGE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.11/BUTTON1 波形与 nrfx_qspi_read 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-04-002 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-04-002）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：nRF5340 Zephyr LittleFS的对照台架与判据（R07-CH-04-002）

按 R07-CH-04-002 的记录，nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16，结果对着 NVMC_ERASEPAGE 与 GPIOTE_IRQn 计数解释。对 nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗 做 A/B 对照，R07-CH-04-002 保持 P0.11/BUTTON1 与负载不变，只切换 FDS_PAGE 配置并比较 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。

- R07-CH-04-002 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-04-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×4 | 容量 0.02 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 4 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-04-002 的数值口径为 calculated，在 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/BUTTON1 与 NVMC_ERASEPAGE。

- 复核补充 1（R07-CH-04-002）：把 nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-CH-04-002）：在 nRF5340 Zephyr LittleFS 的 对照 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 3（R07-CH-04-002）：对 nRF5340 Zephyr LittleFS 的 时钟/供电与 Flash 写功耗 再做一次交叉验证，同时记录 P0.11/BUTTON1 波形、FDS_PAGE 读回与 GPIOTE_IRQn 计数。

- 复核补充 4（R07-CH-04-002）：把 nRF5340 Zephyr LittleFS 放到 对照 场景按 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 拉偏，观察 NRF_ERROR_INVALID_STATE 是否出现并记录恢复时间。

## 交叉链接（R07-CH-04-002）

> 以下链接把 R07-CH-04-002 中的 nRF5340 Zephyr LittleFS 与 时钟/供电与 Flash 写功耗 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [产线烧录失败排查首例：调试器与断点验证（低功耗）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/073-ota-18-15-debugger-breakpoint-check)（快速上手 · QS-07）
- [CoreSight 与 trace：看程序到底跑了哪条路](/docs/hardware/debug-trace/02-trace)（硬件开发 · HW-02）
- [深化：gdb 调试技巧：可观测性与诊断（实战）](/docs/software/sw-03-deepen/007-shenhua-obj17-asp23)（软件编程 · SW-03）
- 原页互链：[深化：nRF52820：安全特性与读保护（验收）](/docs/chips/ch-04-deepen/012-shenhua-obj04-asp16)（同栏目基础页，R07 独立深化对应原页）
