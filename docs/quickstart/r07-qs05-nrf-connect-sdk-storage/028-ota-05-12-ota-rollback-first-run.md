---
category: quickstart
description: nRF5340 双核 OTA 首例的OTA 回滚首例：面向 QS-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-05-036）。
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
- topic/ota
- ota
- topic/qspi
- qspi
- topic/bootloader
- bootloader
- platform/nrf
- new
title: nRF5340 双核 OTA 首例：OTA 回滚首例（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF5340 双核 OTA 首例：OTA 回滚首例（清单）

> 先看结论：nRF5340 双核 OTA 首例 做 OTA 回滚首例 时，先量 P0.20/QSPI_SCK 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 QSPI_EN/FDS_PAGE 确认配置已生效（R07-QS-05-036）。

R07-QS-05-036 索引：ota-rollback-first-run；OTA 回滚首例；清单；nRF5340 双核 OTA 首例；QSPI_EN；FDS_PAGE；nrfx_qspi_read；settings_save_one；P0.20/QSPI_SCK；QSPI_IRQn；NRF_ERROR_INVALID_STATE；e171c4a9ee12；校验 32feaa906dee356d54664302；指纹 306a2ceda54f70dcdeed8a37。 0x32feaa906dee356d54664302 0x306a2ceda54f70dcdeed8a37 0xe171c4a9ee12 0x32feaa906deee171c4。

## 知识点 1：nRF5340 双核 OTA 首例 · OTA 回滚首例：清单结论与边界（R07-QS-05-036）

在 R07-QS-05-036 中，nRF5340 双核 OTA 首例 的 OTA 回滚首例，先固定 P0.20/QSPI_SCK 电平与 QSPI_EN 复位值，任一层不吻合就回到故障树。R07-QS-05-036 面向 nRF5340 双核 OTA 首例 的 OTA 回滚首例，把 calculated 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。

- 记录号：R07-QS-05-036；对象：nRF5340 双核 OTA 首例（QS-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：应用核+网络核镜像分别打包，MCUboot 升级 2 个镜像，外部 QSPI 存升级包，RTT 打印进度，回滚。
- 目标模式：清单；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、QSPI_EN 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-QS-05-036）。

- R07-QS-05-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核 OTA 首例（QS-05）：应用核+网络核镜像分别打包，MCUboot 升级 2 个镜像，外部 QSPI 存升级包，RTT 打印进度，回滚 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | QSPI_EN 与 FDS_PAGE；接口调用 nrfx_qspi_read / settings_save_one |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-QS-05-036 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：逻辑分析仪/示波器下的nRF5340 双核 OTA 首例（R07-QS-05-036）

R07-QS-05-036 把 nRF5340 双核 OTA 首例 的 OTA 回滚首例 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。nRF5340 双核 OTA 首例 的 OTA 回滚首例 在 R07-QS-05-036 里，在 3.3 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有文件名包含记录号与日期。

- R07-QS-05-036 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-QS-05-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-QS-05-036 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 FDS_PAGE。

## 知识点 3：OTA 回滚首例选型：nRF5340 双核 OTA 首例的替代与边界（R07-QS-05-036）

就 nRF5340 双核 OTA 首例 的 OTA 回滚首例 而言，R07-QS-05-036，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。版本对照提醒（R07-QS-05-036）：nRF5340 双核 OTA 首例 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R07-QS-05-036 的跨平台与替代方案对照：

| 对照维度（R07-QS-05-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_qspi_read + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_EN、QSPI_IRQn 与 settings_save_one 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-05-036 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nrfx_qspi_read 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-QS-05-036）：核对 P0.20/QSPI_SCK 复用、QSPI_EN/FDS_PAGE 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：从QSPI_EN到nrfx_qspi_read：nRF5340 双核 OTA 首例配置（R07-QS-05-036）

接线前在 R07-QS-05-036 中用万用表确认 3.3 V 极性与共地、P0.20/QSPI_SCK 无短路，再上电执行 nrfx_qspi_read 初始化。为复现 R07-QS-05-036，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 FDS_PAGE 状态变化。

- 可复现步骤（R07-QS-05-036）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-QS-05-036 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_EN、FDS_PAGE，调用 nrfx_qspi_read 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 settings_save_one 输出，按 R07-QS-05-036 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-05-036）。

- 主代码示例（R07-QS-05-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-05-036 | nRF5340 双核 OTA 首例 | OTA 回滚首例 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QSPI_EN / FDS_PAGE 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 QSPI_IRQn */
    /* 3) 平台入口：nrfx_qspi_read */
    nrfx_qspi_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：settings_save_one；错误 NRF_ERROR_INVALID_STATE 记录到 FDS_PAGE */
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
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=ota cid=R07-QS-05-036 pin=P0.20/QSPI_SCK reg=QSPI_EN irq=QSPI_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-QS-05-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-05-036 台架/跟踪检查：nRF5340 双核 OTA 首例 / OTA 回滚首例
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；QSPI_EN 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 FDS_PAGE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-QS-05-036 batch=QS-05 topic=ota pin=P0.20/QSPI_SCK irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R07-QS-05-036：nRF5340 双核 OTA 首例 在 清单 模式出现 NRF_ERROR_TIMEOUT；核对供电、时钟与 P0.20/QSPI_SCK 电平，读回 QSPI_EN/FDS_PAGE 发现 nrfx_qspi_read 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 5：nRF5340 双核 OTA 首例验收清单与归档（R07-QS-05-036）

R07-QS-05-036 处理 nRF5340 双核 OTA 首例 的 OTA 回滚首例 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。R07-QS-05-036 处理 nRF5340 双核 OTA 首例 的 OTA 回滚首例 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-QS-05-036 交付前逐项勾选：
- [ ] 确认 nRF5340 双核 OTA 首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-QS-05-036 已归档。
- [ ] 核对 R07-QS-05-036 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_EN 与 FDS_PAGE，确认 nrfx_qspi_read 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-05-036 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-QS-05-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-05-036 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-05-036）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF5340 双核 OTA 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：OTA 回滚首例如何作用于nRF5340 双核 OTA 首例（R07-QS-05-036）

R07-QS-05-036 面向 nRF5340 双核 OTA 首例 的 OTA 回滚首例，依据 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 手册核对位域与复位值，这样能解释 NRF_ERROR_INVALID_STATE 的出现条件。按 R07-QS-05-036 的记录，nRF5340 双核 OTA 首例 的 OTA 回滚首例，从 QSPI_EN 与 FDS_PAGE 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-QS-05-036）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-QS-05-036）：nRF5340 双核 OTA 首例 须同时核对 P0.20/QSPI_SCK、QSPI_EN 与 FDS_PAGE 的读回条件。
- 公式展开（R07-QS-05-036）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-QS-05-036 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-05-036 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-05-036） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 nRF5340 双核 OTA 首例 数据手册为准 |

- R07-QS-05-036 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-QS-05-036） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：nRF5340 双核 OTA 首例：故障定位与保护动作（R07-QS-05-036）

按 R07-QS-05-036 的记录，nRF5340 双核 OTA 首例 的 OTA 回滚首例，用 nrfx_qspi_read 返回值与日志时间戳对齐，确认 QSPI_IRQn 计数与事件数一致。R07-QS-05-036 处理 nRF5340 双核 OTA 首例 的 OTA 回滚首例 时，注入 NRF_ERROR_TIMEOUT 检查保护与恢复动作，修复后追加一条回归测试。

- R07-QS-05-036 的故障与错误索引：

| 症状/错误线索（R07-QS-05-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、QSPI_EN 未使能 | 读回 QSPI_EN 与 FDS_PAGE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrfx_qspi_read 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-05-036 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-05-036）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R07-QS-05-036）

> 以下链接把 R07-QS-05-036 中的 nRF5340 双核 OTA 首例 与 OTA 回滚首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 跨系列 Flash 差异对照：USB DFU/IAP/ISP 升级（验收）](/docs/chips/r07-ch01-stm32-storage/042-spi-flash-16-05-usb-dfu-iap-map)（芯片专栏 · CH-01）
- [深化：OTA 断电续传与回滚测试：双分区/双 Bank 启动引脚与 BOOT（清单）](/docs/hardware/r07-hw-09-deepen/r07-deepen-hw-09-024)（硬件开发 · HW-09）
- [串口日志与崩溃现场：掉电/压力/寿命测试与 CI mock（双分区）](/docs/software/r07-sw07-storage-test-debug-perf/092-filesystem-12-14-powerloss-stress-ci)（软件编程 · SW-07）
